# ESP32 I2C identification diagnostic

Standalone classic ESP32 / ESP-IDF v5.5 diagnostic for investigating the GY-87
assembly's missing MPU6050 acknowledgement on 7 November 2026.

Uses SDA21/SCL22 with internal pull-ups. INT is unused. Makes three finite scans
of unreserved seven-bit addresses 0x08..0x77, reporting acknowledgements separately
from probe transport errors. Only at 0x68/0x69, reads register 0x75 at 100 kHz.
The register-pointer transaction selects a register for reading; no sensor
configuration values are written. No motion capture, calibration, magnetometer,
barometer, motor or radio initialization is performed. An ACK alone does not
identify the responding chip or establish bus reliability.

```bash
esp_idf55
cd /home/rbj/Documents/Projects/microDrone/bench-tests/esp32-i2c-identify
idf.py build
idf.py -p /dev/ttyUSB0 -b 115200 flash monitor
```

USB-only with motors/drivers/battery disconnected. Flashing replaces the image
on the ESP32; the standalone raw/correction source and builds are separate in
`../esp32-mpu6050/`. This finite diagnostic finishes and leaves the bus idle.
Disconnect USB before continuity/resistance measurements or wiring changes.
