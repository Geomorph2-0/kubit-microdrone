# INT23 candidate fast attitude bench — 7 November 2026

Same unattended resting USB-only setup as slow run; no deliberate motion.
Separate verified motor-disabled fast image, one initial reset, no radio.
Startup confirms SDA21/SCL22/INT23, 400 kHz I2C / configured 1000 Hz sampling,
±16 g/±2000 dps range readback. Gyro calibration completed at 6045 ms.

Six-minute capture; preselected stationary window 50000–350000 ms. Final periodic
counter at 355317 ms: ok=347643 failed=0 invalid=0. Within window, 291956
successful reads over 295.030 s = 989.581 serviced reads/s. This is below the
configured 1000 Hz rate; no lossless/every-interrupt-service claim. No reported
I2C/invalid faults, timeout, sample-gap stop or subsequent application startup.

1493 selected attitude rows, processed norm mean 1.002950 g, SD 0.001579 g;
paired raw norm mean 1.074380 g. Roll range 0.41–0.49°, pitch −2.27 to −2.21°,
yaw −0.11→+0.63° across window. Relative heading remains unreferenced.
1760 parseable attitude rows overall; one incomplete final row outside window
excluded. Largest selected logged-attitude gap 201 ms (not acquisition interval).
Preboot fragments preserved, origin unresolved. One complete application startup.
Known warnings retained: physical4MB/image2MB, pull-up advisory, provisional
coefficients. No hardware pull-up changes made. Time-limit/capture_end present.

Runtime static behavior is encouraging; calibration transfer across all poses,
handling/dynamic checks, sample-delivery completeness, motor-vibration and flight
acceptance remain unresolved. Restore tested slow image after this capture.
