# Soldered sensor assembly recheck — 7 November 2026

**Status: standalone recheck and INT23 static attitude checks complete; [latest results](HW123_INT23_ATTITUDE_2026-11-07.md). Slow INT23 candidate installed, recorder closed; attitude tilt/return next.**

**Current next-phase wiring decision:** INT → GPIO23 replaces GPIO19 at Joseph's
request for soldering convenience. Candidate firmware rebuilt/flashed for 23;
Joseph confirmed soldering and live interrupt-driven samples verified INT23. SDA21/SCL22 remain unchanged. References
to INT19 below describe the earlier configuration/history.


**Latest assembly change:** Joseph removed the GY-87 and soldered/glued the original
HW-123 to the ESP32 using the same configuration. The [new identification capture](evidence/2026-11-07/hw123-soldered-identify-01/NOTES.md)
returned address 0x68 and WHO_AM_I=0x68 in all three passes, with no transport
errors. The GY-87 diagnosis below is historical and its cause remains unresolved.
Joseph confirms the HW-123 is now component side up, hands-free on support, with
USB only and motors/drivers/battery disconnected. Restore the verified original
correction-trial image and retain its coefficients unchanged for independent checks.
Latest [face-down repeat](evidence/2026-11-07/hw123-soldered-motion-02/NOTES.md):
149 readings, corrected mean 1.002384 g, SD 0.001956 g, no reported sensor faults.
Recorder stopped. Four edges and a return check within one continuous recording
remain pending; this repeat required a reset after the earlier recorder ended.
E19 reported header-down/observed +X restart is saved: corrected mean 0.998745 g,
no reported sensor faults, one malformed sample excluded; hand-supported only.
E18 reported header-up/observed −X is saved but confirmed hand-supported; only
this edge was held, while earlier flat up/down captures were hands-free. Treat
remaining edge captures without a base as orientation/connection observations;
stationary edge validation remains deferred.
Motor vibration tolerance is not established by this mounting or address scan.

## Earlier GY-87 investigation

Joseph reports soldering a module directly to the ESP32 and securing it with
double-sided tape. He corrected his initial “GY-97” description to **GY-87 with
MPU6050**, and requests using only acceleration/gyro functions, leaving the
magnetometer and BMP sensor unused. MPU6050 identity is user-reported and awaits
hardware readback.

Joseph confirms USB connection with everything else disconnected and the same
3V3/GND/SDA21/SCL22/AD0 wiring, except **INT/GPIO19 is unsoldered**. INT is not
required by the standalone polling diagnostic; the later ESP-Drone attitude
bench does require it. Whether this is the same physical unit used on 5 November
or a replacement is still not explicit; use raw readings initially and do not
accept the old module-specific correction without resolving provenance.
After reconnecting the data cable, CP2102 appeared on `/dev/ttyUSB0`.
The [startup capture](evidence/2026-11-07/gy87-assembly-01/NOTES.md) confirms
the standalone diagnostic boots, but neither 0x68 nor 0x69 acknowledges.
No WHO_AM_I or motion samples were obtained. No firmware was flashed.
Recording is stopped. Joseph confirms the module's **3V3** pin is connected to
ESP32 3V3 and main SDA/SCL are soldered correctly. These are reported connections,
not yet continuity or voltage measurements. Next measure 3V3, SDA and SCL against
GY-87 GND with USB connected and a meter in DC-voltage mode. The diagnostic has
finished its probes, so the bus should be idle. Record actual values before
changing the supply wiring, adding pull-ups or attributing the fault to a chip.
Use continuity/resistance measurements only with power disconnected.

**Reported voltage results:** Joseph measured **3.22 V on each of 3V3, SDA and
SCL**, relative to module ground. This supports module-header power and high idle
bus levels; it does not prove continuity to the MPU6050, dynamic bus operation or
sensor health. The [separate address scan](evidence/2026-11-07/gy87-identify-01/NOTES.md)
was built, flashed and captured: all three passes reported **0 ACK, 112 no-ACK,
0 transport errors** over 0x08..0x77. No identity read or sensor configuration
occurred. The board now runs the finite `kubit_i2c_identify` diagnostic; the older
motion diagnostic is preserved separately and must be restored for motion capture.

**Reported unpowered resistance results:** Joseph reports zero for probes touching
and for all four end-to-end connections: ESP32 GND → module GND, 3V3 → 3V3,
GPIO21 → SDA and GPIO22 → SCL. These match the reported probe baseline and support
continuity along the connections at the meter's displayed resolution. They do not
exclude bridges between different nets or establish sensor health.

**Reported cross-pin readings (USB unplugged, requested 20 kΩ range):**
SDA ↔ SCL displayed `4.52` (approximately 4.52 kΩ); SDA ↔ 3V3 and SCL ↔ 3V3
both displayed `1` with no change (interpreted as overrange). No low-resistance
short is indicated across these three pairs. Overrange is not proof of an open
circuit or absent pull-ups; in-circuit paths and board layout remain unresolved.

Next obtain clear photographs of the actual module markings, power-pin labels
and soldered connections, with USB unplugged. Only photograph the underside if
already accessible; do not pry apart the taped assembly. Identify the board power
and pull-up paths before further targeted measurements or rewiring. No particular
failed joint/chip is established; motion testing still requires a responding IMU.

Soldered connections and a fixed mounting may reduce contact faults and handling
movement. They do not establish sensor accuracy, insulation, calibration or
flight readiness. No specific earlier faulty contact has been identified.

## Session plan

1. With USB disconnected, inspect solder joints for bridges and check that exposed
   contacts on the two boards cannot touch. Verify 3V3/VCC, common ground, SDA21,
   SCL22 and grounded AD0. The standalone diagnostic does not use INT; INT19 may
   remain connected for the later ESP-Drone test. Keep motors/drivers/battery
   disconnected.
2. Confirm module identity/provenance and restore host USB detection. Capture startup and verify
   the installed image before deciding whether a flash is needed. The expected
   standalone banner is `5 November HW-123 candidate`; that diagnostic expects
   MPU6050 identity 0x68 and refuses configuration for a different identity.
   Confirm the reported GY-87 MPU6050 identity before accepting its readings.
   A replacement module needs its own calibration; old corrected fields cannot
   be treated as calibrated for it. Leave magnetometer/barometer configuration
   unused as requested.
3. Rest the complete assembly component side up, referring to the sensor module's
   orientation, on a firm nonconductive support. Record two minutes hands-free.
   Retain the complete log; use a labelled settled 30-second baseline window.
4. Slowly reposition the complete assembly through component side down, header
   edge up/down, and the two remaining opposite edges. Do not bend the soldered
   connections or pull the USB cable. For each face, let the support carry the
   assembly, allow five seconds settling and record at least ten seconds.
   Fixed mounting does not make a hand-held assembly stationary. If a face cannot
   rest hands-free, mark that limitation explicitly.
5. Return to the exact initial support placement, settle five seconds, then record
   another 30 seconds. Do not reset between poses.
6. On any invalid payload, read failure or unexplained reset, preserve the log and
   stop the trial before inspecting connections with USB disconnected.

## Analysis and decision

Preserve a new dated raw capture and pose markers under
`docs/hardware/evidence/2026-11-07/`, without modifying older evidence. Report
sample counts, malformed/excluded rows, all fault counters and reset history.
Compare per-face raw/corrected magnitude mean, population SD and departure from
1 g; compare initial/final mean vectors as well as magnitudes. Raw gyro means
may retain bias in this standalone diagnostic; ESP-Drone separately estimates
gyro bias at startup.

If the module is unchanged, initially retain the 5 November coefficients so the
new capture is an independent check. Do not fit new coefficients to this capture
and then call that same data independent validation.

T08 acceptance requires supported, identifiable faces, no detected sensor faults,
per-face improvement without hidden regressions and a consistent return. An
ambiguous/noisy result remains inconclusive. This slow polling test cannot
establish the later 400 kHz / 1 kHz ESP-Drone reliability or flight acceptance.

[Prior results](HW123_VALIDATION_2026-11-05.md) ·
[Standalone procedure](HW123_CORRECTION_TRIAL.md) ·
[Prepared ESP-Drone integration](../../esp-drone/docs/kubit-hw123-integration.md)
