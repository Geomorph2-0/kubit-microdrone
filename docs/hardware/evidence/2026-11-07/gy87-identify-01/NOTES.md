# GY-87 address scan — 7 November 2026

Result: zero responding addresses across three complete scans of 0x08..0x77.
Each pass reported ack=0, no_ack=112, transport_errors=0. No WHO_AM_I read was
possible, and no motion samples were collected. A lack of probe transport errors
is not proof that the physical bus or sensor is healthy: no device acknowledged.

Joseph reported module-side 3V3/SDA/SCL each measured 3.22 V to GY-87 GND.
These measurements establish header supply/high idle levels only. Missing INT19
is irrelevant to this diagnostic. Module identity remains reported GY-87/MPU6050,
not established by identity readback. Prior calibration applicability is unresolved.

The separate `bench-tests/esp32-i2c-identify` project built with ESP-IDF v5.5.
The first flash attempt failed before opening the port because an ESP-IDF monitor
held it; Joseph closed that monitor. The retry succeeded and esptool verified
all three written images. The board now has `kubit_i2c_identify`, not the former
motion/correction diagnostic or the prepared ESP-Drone bench. It makes address
probes and conditionally an identity-register read, with no configuration of
magnetometer, barometer, motion sensor, motors or radio.

The capture helper intentionally reset once for startup and was stopped normally
after the finite scans. Repeated `from app_main()` fragments before the complete
boot sequence are preserved; their origin is unresolved and they are not treated
as independent resets or scan results. There is one complete identification
application startup in the retained capture.

Next requested measurements: with USB disconnected, compare probe-short resistance
with end-to-end GND, 3V3, GPIO21-to-SDA and GPIO22-to-SCL resistances. Actual readings
are pending. Do not diagnose a specific bad joint or failed chip without them.
