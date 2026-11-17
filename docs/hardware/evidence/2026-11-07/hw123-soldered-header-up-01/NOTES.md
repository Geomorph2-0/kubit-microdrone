# HW-123 reported header-edge-up capture — 7 November 2026

User initially replied ready to the header-edge-up instruction, then explicitly
clarified that this pose was held/steadied by hand because no edge support was
available. He confirmed ONLY this edge capture was hand-supported; earlier
component-up/down recordings were hands-free. USB-only
configuration unchanged. Separate capture, one intentional reset, no flash.
The expected sensor address/identity 0x68 and original correction banner appear.

Window predefined before analysis: 13000–43000 ms, 149 readings. Initial marker
suggested 10000–40000; before that window began, windows.json selected
13000–43000 to allow five seconds after the marker at 7543 ms.

Raw mean magnitude 0.970218 g; corrected mean 1.003217 g, population SD 0.001937 g.
Corrected mean axes [-1.002898, 0.020359, -0.012603] g: measured face is -X.
This differs from the historical header-up/+X label; retain both reported pose
and measured axes rather than forcing the old naming. Opposite edge should
supply the missing +X observation if positioned oppositely.

Gyro population SD [0.221342, 0.879281, 0.140418] degrees/s exceeds the flat
baseline; corrected Z-axis SD 0.007931 g. Magnitude stability alone does not
establish a stationary pose. Confirmed hand support means this recording cannot
validate stationary accuracy/noise or independent six-face calibration. It retains
value for observed orientation and transaction reliability. No coefficient refit.

311 parseable samples in complete capture; no excluded sample records or reported
sensor faults; one complete application startup. Repeated incomplete preboot
sample/boot fragments are preserved, origin unresolved. These do not establish
multiple complete boots, and are not analyzed as motion samples. STOP and
capture_end markers present. Recorder closed normally.

Next: reported header edge down, then both remaining side edges as explicitly
hand-supported orientation/connection checks while edge support is unavailable.
Stationary edge validation remains deferred. A continuous hands-free flat
baseline/return check can still be performed. Recorder is stopped.

Provenance amendment: raw serial and marker files remain unchanged. The original
marker describing hands-free readiness is superseded by the user clarification
above. Window/analysis labels corrected; numeric results unchanged. Manifest
regenerated to cover these metadata changes.
