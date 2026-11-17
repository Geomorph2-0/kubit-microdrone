# HW-123 header-edge-down, restarted window — 7 November 2026

User confirmed ready following explicit hand-supported instructions. USB-only
setup unchanged; separate capture with one intentional reset, no reflash.
Startup confirms expected identity 0x68 and original correction firmware.

Initial predefined 10000–40000 ms window began in the same -X orientation as
E18, then included repositioning. User requested "start again". Restart marker
at 46823 ms; predefined replacement 52000–82000 ms gives over five seconds
settling and 30 seconds recording. Initial data retained and excluded from this
pose analysis; no second hardware reset. Actual selected pose is +X, opposite E18.

149 parseable selected samples. Raw mean magnitude 1.043075 g; corrected mean
0.998745 g, population SD 0.001685 g. Corrected mean axes
[0.998589, 0.013485, 0.010582] g. Gyro SD [0.033412, 0.615316, 0.052948]
degrees/s; hand influence remains. Functional evidence only, not stationary
noise/accuracy or independent calibration acceptance; coefficients unchanged.

Complete capture: 500 parseable samples, one malformed sample (line 455,
inside selected window; excluded, largest selected gap 400 ms), no reported
sensor faults, one complete application startup. Incomplete preboot fragments
preserved, origin unresolved. STOP/capture_end present; recorder closed normally.

Next: two remaining side edges for hand-supported orientation/connection checks.
Stationary edge validation deferred until support is available. Continuous
hands-free flat baseline/return remains pending; separate resets preclude treating
these captures as one continuous return test.
