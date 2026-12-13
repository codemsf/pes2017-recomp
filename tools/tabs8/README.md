# Galaxy Tab S8 (SM-X706B, Snapdragon 8 Gen 1 / Adreno 730, 2560x1600 16:10)

- **16:10 full screen:** the runtime only widened the cameras for screens wider than 16:9, so a
  16:10 tablet got bars. `runtime/main.cpp` (Widen) and `runtime/gpu/vulkan/presenter.cpp`
  (Letterbox) now take any aspect from 1.3 to 3. For the 0.2.0 release APK, `patch_aspect.py`
  makes the same change in the shipped `libpes17.so` (re-sign it afterwards; uninstall the
  official build first and move `files/game` and `files/saves` out of the way).
- **Sharper picture:** `env_override` here goes to
  `/sdcard/Android/data/com.pes2017.recomp/files/env_override`. It draws the scene at full
  1280x720 instead of 0.75 and upscales with FSR. Menus hold about 60 fps on the Tab S8.
