"""Patch a release libpes17.so so PES17_ASPECT accepts 16:10 (Galaxy Tab S8, 2560x1600).

The release build only takes an aspect wider than 16:9: both Widen (main.cpp) and the
presenter's Letterbox compare against one double, 16/9 + 0.01, in .rodata. Lowering it
to 1.3 lets 1.6 through; the source fix for later builds is in the same commit.

usage: python tools/tabs8/patch_aspect.py <in.apk> <out-unsigned.apk>
then:  zipalign -f -p 4 out-unsigned.apk out.apk && apksigner sign --ks <keystore> out.apk
"""
import struct, sys, zipfile

SO = "lib/arm64-v8a/libpes17.so"
OLD = struct.pack("<d", 16 / 9 + 0.01)
NEW = struct.pack("<d", 1.3)

src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
lib = bytearray(zin.read(SO))
if lib.count(OLD) != 1:
    sys.exit(f"expected the 16/9+0.01 constant once, found {lib.count(OLD)}: a different build")
at = lib.find(OLD)
lib[at:at + 8] = NEW
print(f"patched {SO} at file offset {at:#x}")
with zipfile.ZipFile(dst, "w") as zout:
    for info in zin.infolist():
        data = bytes(lib) if info.filename == SO else zin.read(info.filename)
        copy = zipfile.ZipInfo(info.filename, info.date_time)
        copy.compress_type, copy.external_attr = info.compress_type, info.external_attr
        zout.writestr(copy, data)
