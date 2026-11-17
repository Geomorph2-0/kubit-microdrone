# Actuator decision after the SG90 travel test

The user measured approximately 0°, 90°, 180° at 500, 1500, 2500 us and found
only minimal further movement outside that interval. Treat the available SG90s
as 180° positional actuators. The extended-range software experiment is cancelled.
These are user observations, not instrumented results acquired by the agent.

The existing two-axis layout and 45° in-plane breakout-board mounting require
90° pitch travel and 270° roll travel. Two direct-drive 180° SG90s cannot execute
that pose table. This statement concerns the verified layout, not a proof about
every possible two-joint mechanism. Two rotational degrees of freedom remain
sufficient; travel limits, not a missing orientation axis, are the issue.

| Option | Actuators | Consequence |
|---|---|---|
| Wider-travel positional roll actuator | One SG90 + one roll actuator with at least 280° measured travel including reserve | Simplest arm mechanism; retains the reviewed concept |
| Roll transmission increasing output travel 2:1 | Two SG90s | 135° input gives 270° output ideally; adds support, transmission parts, backlash and halves ideal output torque |
| Two serial roll stages | Three SG90s total | Shares 270° roll between two stages, 135° each; adds moving mass, cradle and wiring |

For the original priority of a simple two-actuator cardboard prototype, retain
one SG90 for pitch and use a wider-travel positional roll actuator. If retaining
SG90s for every actuator is the priority, a third SG90 is a viable direct-drive
alternative. Do not add an ordinary vertical base-yaw stage: yaw about world
vertical leaves gravity expressed in the sensor unchanged and does not fix the
missing calibration faces.

## Three-SG90 alternative: verified kinematics only

Mount B and C in serial roll stages with parallel/coaxial output directions.
B's horn carries C's body through a cradle; C's horn carries the tray. Their
effective roll angles add. This is not a pair of motors rigidly driving the
same shaft. Coaxial output lines need an axially stacked arrangement and a
cradle that clears both bodies and horns; mounting-direction signs must be
measured. The full breakout board retains its 45° in-plane mounting.

Index the tray so centered B and C give net tray roll 45°. Then

`R = Ry(a) Rx(45°) Rx(qB) Rx(qC) Rz(45°)`

with `qB = qC = (b - 45°)/2`. Angles below are physical joint angles relative
to each servo's measured center, not Arduino degree commands.

| Face up | Pitch a | Roll B qB | Roll C qC | Net tray roll b |
|---|---:|---:|---:|---:|
| +X | -45° | +22.5° | +22.5° | +90° |
| -X | +45° | -67.5° | -67.5° | -90° |
| +Y | +45° | +22.5° | +22.5° | +90° |
| -Y | -45° | -67.5° | -67.5° | -90° |
| +Z | 0° | -22.5° | -22.5° | 0° |
| -Z | 0° | +67.5° | +67.5° | 180° |

All six specific-force vectors were verified numerically using `R.T @ [0,0,1]`;
results are in `sg90-180-decision.json`. Pitch needs ±45°, and each roll servo
needs ±67.5°, leaving nominal 22.5° reserve per roll end within a centered 180°
range. Real indexing, pulse maps and reserve must be checked on the units.

This alternative is not yet a fabrication-ready design. The extra moving servo
changes reach, torque, clearance and cable loops. The existing review drawings
and collision results apply only to the two-actuator concept; they must not be
reused as validation of the three-servo alternative.
