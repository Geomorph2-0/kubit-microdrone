# GY-87 assembly startup — 7 November 2026

Result: ESP32 boots, but neither MPU6050 candidate address acknowledges.

The user clarified GY-87 with MPU6050, leaving magnetometer/BMP functions unused.
Reported same 3V3/GND/SDA21/SCL22/AD0 connections as the earlier setup, except
INT/GPIO19 is unsoldered. USB-only, everything else disconnected. Whether the
GY-87 is the same physical module used on 5 November remains unresolved.

USB detection was initially absent. After the user reconnected a data cable,
the host detected CP2102 on /dev/ttyUSB0. No firmware was flashed. The capture
helper intentionally reset once to record startup, which identified the installed
standalone 5 November candidate. It uses GPIO21/22 polling and does not require INT.

At device time 303 ms, address 0x68 returned ESP_ERR_NOT_FOUND; at 313 ms,
0x69 returned ESP_ERR_NOT_FOUND. The firmware returned without configuring a
sensor or acquiring samples. No WHO_AM_I value was obtained. This is not a
calibration or sensor accuracy result. Old candidate coefficients were not used
on any fresh samples because none were acquired.

Recording stopped normally. User was instructed to unplug USB before checking
joints/power/wiring. Exact GY-87 power-pin label and main SDA/SCL routing are the
next requested checks. Do not attribute the failure to missing INT19 or declare
a specific solder joint/power-path failure without further evidence.
