# Preserved ESP32-S3 diagnostic build

Copied before switching the working ESP-Drone tree to classic ESP32.
Built with ESP-IDF v5.5 from ESP-Drone commit 9d5a4f8, using the portable
safe profile and native Wi-Fi. The user successfully compiled this firmware;
no board runtime, sensor or motor test was performed.

The sdkconfig files, dependency lock and flash artifacts are retained here.
These binaries target ESP32-S3, not classic ESP32. The active ESP32 build is
in ../../esp-drone/build/.
