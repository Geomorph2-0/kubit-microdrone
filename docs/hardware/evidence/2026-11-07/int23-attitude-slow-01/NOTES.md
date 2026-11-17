# INT23 candidate slow attitude bench — 7 November 2026

Joseph selected GPIO23 and reported soldering INT to it, then authorized
unattended checking while leaving the PC. USB-only setup carried forward; motors,
drivers and battery remained excluded. Pose was not freshly confirmed after
soldering; telemetry shows a resting +Z orientation. No deliberate motion test.

Verified motor-disabled candidate flashed; image hash is recorded in
../int23-candidate-build/verification.json. Startup confirms SDA21/SCL22/INT23,
100 kHz I2C / 100 Hz sampling, ±16 g accelerometer / ±2000 dps gyro readback.
Gyro calibration completed at 18320 ms. Interrupt-driven sample flow establishes
functional INT23 delivery. No radio, controller, motor or PWM initialization.

Six-minute capture includes preselected 50000–350000 ms observation window.
Final periodic counters at 355950 ms: ok=35092 failed=0 invalid=0 (further reads
may occur after this counter). Within window counters: 29559 successful reads
in 295.555 seconds, about 100.012/s. No reported faults, sample-gap stop or
application restart. Counters represent serviced reads, not every sensor sample.

1427 parsed attitude rows in selected window; processed acceleration magnitude
mean 1.002696 g, SD 0.001263 g; paired unfiltered raw norm mean 1.073889 g.
This supports plausible correction at this resting orientation/range, not full
±16 g cross-range calibration validation. Roll range 0.30–0.39°, pitch
−2.31 to −2.23°. Yaw changed from −0.16° to −3.34° within the window; relative
heading remains unreferenced, not a compass result.

1625 parsed attitude rows in entire capture; two malformed rows within selected
window excluded (largest logged attitude gap 420 ms). UART/log corruption is
not counted as an I2C fault; origin remains unresolved. One application startup.
Known warnings retained: 4 MB physical vs 2 MB image, I2C pull-up advisory and
provisional cross-range coefficients. No pull-up hardware change inferred.
Time-limit/capture_end markers present; recorder closed normally.
