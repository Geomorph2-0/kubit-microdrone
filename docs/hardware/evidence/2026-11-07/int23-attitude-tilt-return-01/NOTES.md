# INT23 attitude tilt/return attempt 01 — 7 November 2026

Outcome: startup I2C timeout; no motion trial, gyro calibration or attitude
stream began. Joseph confirmed component-up, hands-free on firm nonconductive
support, USB only, cable slack, with motors/drivers/battery disconnected.
Same installed verified slow INT23 candidate, no flash; one initial intentional
ESP32 reset. Do not treat earlier successful static runs as continuous proof of
connection health at this later startup.

At 2443 ms the I2C driver reported hardware timeout/transaction failures. At
2451 ms MPU6050 connection check failed, followed by critical IMU unavailable,
stabilization disabled and attitude task not started. No range readback or gyro
calibration appeared. No successful/failed streaming counters exist for this
attempt; their absence is not zero failed reads. Failure occurred during I2C
bring-up, not a demonstrated INT23-delivery failure. Root cause unresolved.

Planned baseline 30000–60000 ms was not acquired. Zero attitude rows. Raw log
retained; recorder stopped normally at about 50 seconds with STOP/capture_end
markers. Original slow sensor-only image remains installed; stabilization/motor
outputs disabled. No additional movement instructions given.

User asked to unplug USB, inspect for touching exposed contacts/solder bridges,
reconnect and leave flat/hands-free before one fresh startup. Confirmation
pending. No automatic repeated resets, rewiring or calibration refit.
