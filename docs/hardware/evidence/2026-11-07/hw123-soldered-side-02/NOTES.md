# HW-123 opposite remaining side (-Y) — 7 November 2026

User ready before capture; hand-supported under established session plan.
USB only, original correction firmware unchanged, one intentional reset, no flash.
Expected identity 0x68 and candidate banner confirmed. Predefined 10000–40000 ms
window: 149 readings, measured -Y; largest selected gap 210 ms.

Raw mean magnitude 0.994184 g; corrected mean 1.007071 g, population SD 0.019000 g.
Raw absolute mean error 0.005816 g versus corrected 0.007071 g: correction did
not improve mean magnitude error in this window. Retain this result rather than
selecting a quieter segment. Corrected mean axes [0.027718, -1.006542, 0.003497] g;
gyro SD [0.807627, 1.255162, 1.374071] degrees/s. Hand support/motion prevents
stationary calibration inference; do not refit coefficients from this window.

Complete capture: 292 parseable samples, one truncated final sample outside the
window excluded, no reported sensor faults, one complete application startup.
Preboot garbled fragments preserved, origin unresolved. STOP/capture_end present;
recorder stopped normally. All six directions now observed with mixed support.

Next: new hands-free flat baseline and return within one continuous capture;
prior captures had resets between poses. Stationary edge validation deferred.
