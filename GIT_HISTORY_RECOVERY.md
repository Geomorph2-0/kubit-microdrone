# Git history recovery

Date: 17 November 2026, Africa/Lagos.

This record explains how the Kubit workspace was put under version control.
The work it covers was done from 16 October to 16 November 2026, and none of
it had been committed before this recovery.

## 1. Original state (before 17 Nov)

| Path | State |
|---|---|
| `microDrone/` (root) | **Not a Git repository.** About 400 project files, plus about 940 MB of local environment and build output. |
| `esp-drone/` | A clone of `github.com/espressif/esp-drone`. `master` was at `9d5a4f8`, the same as `origin/master`. No local commits or stashes. 10 tracked files were modified and 14 paths were untracked. |
| `crazyflie-clients-python/` | A clone of `github.com/qljz1993/crazyflie-clients-python`. `master` was at `76d5093`. No local commits. `setup.py` and `RELEASE-VERSION` were modified. |

The user's fork `github.com/Geomorph2-0/esp-drone` already existed. It has a
single branch, `master`, at `9d5a4f8`, with no Kubit work on it.

Before any change, the following were backed up to the session scratchpad:
- a tarball of each clone's `.git` directory;
- the full working diffs;
- a tarball of the untracked esp-drone files.

## 2. Repository layout now

Updated 17 Nov 2026, after the uploads:

```
microDrone/            Git repo, branch main
│                      remote origin = github.com/Geomorph2-0/kubit-microdrone (PRIVATE)
├── esp-drone/         SUBMODULE → github.com/Geomorph2-0/esp-drone (PUBLIC fork),
│                      branch kubit/main, pinned at 2e7edf4 (was 2c4fed2 until 18 Nov)
│                      (inside: origin = Espressif, kubit = fork; master = upstream 9d5a4f8)
└── crazyflie-clients-python/   separate repo, ignored here; Kubit fix on local kubit/main only
```

- In both clones, `master` is unchanged and still equals upstream.
- Upstream history is preserved in both clones. No reset, stash, clean,
  checkout of files, rebase or force was used anywhere.
- Earlier the same day, before the uploads were approved, `esp-drone/` was
  ignored here and no remotes existed (commit `e1d3d1a`).

### Cloning

```bash
git clone --recurse-submodules https://github.com/Geomorph2-0/kubit-microdrone.git
```

The main repo is private, so each teammate needs access to it. The firmware
fork is public. Ignored items (`.venv`, build output, the reference STLs, the
prototype zip, cfclient) are not included in a clone. Rebuild them as the
README and `CLAUDE.md` describe.

### After a firmware change

1. Commit in `esp-drone` on `kubit/main`.
2. Run `git -C esp-drone push`.
3. In the root, run `git add esp-drone`, commit the new pointer, then `git push`.

## 3. ESP-Drone integration strategy

**Target:** ESP-Drone becomes a submodule of this repo, pinned to `kubit/main`
on the user's fork. The fork's `master` stays a plain mirror of Espressif, so
GitHub's "Sync fork" keeps working, and upstream updates can be merged into
`kubit/main` deliberately.

**Status: Done, 17 Nov 2026** (user approved the upload plan).
- `kubit/main` was pushed to the fork, where it was `2c4fed2` on 17 Nov and is
  `2e7edf4` since 18 Nov (docs-only commit on top). The fork's
  `master` is still `9d5a4f8`.
- The existing clone was adopted in place as a submodule
  (`git submodule add` reported "Adding existing repo").
- Submodule commit: `5a8f9aa`.

**Earlier:** until the user approved the upload, `esp-drone/` was listed in
`.gitignore`. Without the upload, a submodule link would have pointed at a
commit that no one else could download. These are the commands that were then
run. Nothing was moved or re-cloned.

```bash
git -C esp-drone remote add kubit https://github.com/Geomorph2-0/esp-drone.git
git -C esp-drone push -u kubit kubit/main
# in the root: delete the /esp-drone/ line from .gitignore, then
git submodule add -b kubit/main https://github.com/Geomorph2-0/esp-drone.git esp-drone
git commit -m "chore: add ESP-Drone fork as submodule pinned to kubit/main"
```

Licence: ESP-Drone is GPL-3.0. If firmware ships in the kit, its source must
be available. A public `kubit/main` on the fork satisfies that.

`crazyflie-clients-python` stays an independent clone with no fork. Its single
fix lives only on its local `kubit/main` branch.

## 4. Reconstructed timeline and how the history was split

The evidence, in order of priority:
1. existing Git state;
2. the 2 Nov workspace manifest (`archive/organization-2026-11-02/manifest.json`);
3. the 7 Nov repository audit patches (`docs/planning/repository-audit-2026-11-07/`);
4. the tracker change log and evidence register E01–E43;
5. file modification times, used only as support.

Splitting esp-drone used primary evidence, not timestamps:
- **2 Nov manifest:** the only local changes were the README note,
  `docs/kubit-esp32.md` and `sdkconfig.defaults.esp32`. These became commit 1.
- **7 Nov audit patches:** applying them to `9d5a4f8` in a scratch directory
  rebuilt the 7 Nov tree. Commit 2 (`54e5f50`) is byte-identical to that tree,
  and this was checked file by file.
- **After 7 Nov:** everything that differs from the 7 Nov tree is the
  13–16 Nov motor-bench work and the 14 Nov soundTest fix. These became
  commits 3 and 4.
- **Not split:** the IMU bench and the HW-123 candidate stay in one commit.
  They share `hw123_bench_candidate.h`, and their changes interleave in
  `sensors_mpu6050_hm5883L_ms5611.c`. Splitting them would have meant
  inventing an intermediate file that never existed.

| Dates (2026) | Milestone | Evidence | Confidence |
|---|---|---|---|
| 16 Oct – 2 Nov | Planning, BOM, component review, applications | E11 | High |
| 31 Oct | Clones; ESP32-S3 archive; classic ESP32 config | E10 | High |
| 2 Nov | Workspace reorganization; chip, flash and clock bring-up | E09, E01 | High |
| 2–7 Nov | IMU attitude bench, slow mode, HW-123 candidate, INT23 | E02–E08, E12, E13, E23–E31 | High |
| 6 Nov | IMU fixture reviews; SG90 tester | mtimes only | **Medium** |
| 7 Nov | GY-87/HW-123 assembly evidence; I2C identify; repo audit | E14–E31 | High |
| 10–11 Nov | One-motor bench; Milestone 1 demo | E32, E33 | High |
| 12–13 Nov | Superseded frame; Kubit OpenSCAD frame | E34, E35 | High |
| 13–16 Nov | ESP-Drone motor bench; four-motor GPIO bench; motor tests | E36–E43 | High |

## 5. Commits created

All commits carry real commit dates (17 Nov 2026). Each body cites its
evidenced work dates and E-numbers. Per the project rule, no attribution
trailers were added.

### esp-drone, branch `kubit/main` (based on `9d5a4f8`)

| SHA | Message |
|---|---|
| `99cffd9` | chore(kubit): add classic ESP32 DevKit diagnostic configuration |
| `54e5f50` | feat(kubit): add MPU-6050 attitude bench and HW-123 correction candidate |
| `04f9926` | feat(kubit): add propeller-free motor bench safety layer |
| `2c4fed2` | fix(system): skip soundTest when no buzzer is fitted |
| `2e7edf4` | docs(kubit): sync motor-bench status and add four-channel net list (18 Nov, docs only) |

One change of my own is in `04f9926`: three new `.gitignore` lines for the
generated `build-kubit-motor-bench/` and `sdkconfig.kubit-motor-bench(.old)`.
This matches the existing ignore lines for the imu-bench profile. Apart from
that, the tracked and untracked Kubit files were verified to be exactly the
pre-recovery working tree.

### crazyflie-clients-python, branch `kubit/main` (based on `76d5093`)

| SHA | Message |
|---|---|
| `2fbd9ed` | fix(setup): pin setuptools<82 for pkg_resources |

### microDrone root, branch `main`

| SHA | Message |
|---|---|
| `50fdd89` | chore: initialize Kubit project repository and ignore rules |
| `3c5a43f` | docs: add project planning, BOM, component review and application drafts |
| `875cb61` | chore(archive): preserve 31 Oct exports, drafts, environment and ESP32-S3 firmware |
| `60b1f8a` | chore(archive): record 2 Nov workspace reorganization |
| `75c9cab` | feat(bench): add standalone ESP32 MPU-6050 bench and HW-123 calibration tools |
| `e1a2353` | docs(evidence): add 4-5 Nov HW-123 captures and calibration reports |
| `a668e98` | docs: add IMU fixture concept reviews |
| `916ae0e` | test(bench): add Arduino SG90 Mega travel tester |
| `23a5c3b` | feat(bench): add I2C identify image and 7 Nov HW-123/GY-87 assembly evidence |
| `50adaad` | docs: add 7 Nov repository audit and change history |
| `216c6e5` | feat(bench): add one-motor AO3400 bench and motor-channel planning |
| `a16e536` | feat(bench): add Milestone 1 combined demo image |
| `5b5fb41` | feat(cad): add first frame prototype (superseded) |
| `ffd51a9` | feat(cad): add parametric Kubit OpenSCAD frame |
| `1b8f365` | feat(bench): add four-motor GPIO bench and motor test tool |
| `39c720f` | test: record ESP-Drone motor-bench runs and link-timeout tool |
| `b88eb2e` | docs: add project tracker, evidence register, handoff, README and agent rules |
| `e1d3d1a` | chore: ignore esp-drone clone until its fork branch is pushed |
| `e969c30` | docs: add Git history recovery record |
| `5a8f9aa` | chore: add ESP-Drone fork as submodule pinned to kubit/main |
| `ef4ffda` | docs: record GitHub remotes and submodule link |
| `93c9f15` | docs: record motor-bench build from fresh GitHub clone |
| `a66154e` | docs: add 18 Nov repository audit and sync project status |
| (this update) | chore: update esp-drone submodule to 2e7edf4 |

How the root commits were built:
- A script assigned each of the 393 candidate files to exactly one commit, and
  confirmed that none was missed or listed twice.
- Before each commit, the staged file list was checked against its assignment.
- `git add .` and `git add -A` were never used.
- Raw evidence captures are committed unchanged.

## 6. Excluded files (still on disk)

| Path | Reason |
|---|---|
| `.venv/` | Local environment with absolute paths (587 MB) |
| `esp-drone/`, `crazyflie-clients-python/` | Separate repositories |
| `bench-tests/*/build/`, `bench-tests/*/sdkconfig`, `*.old` | ESP-IDF generated (about 355 MB). `sdkconfig.defaults` is the source |
| `__pycache__/`, `*.pyc` | Bytecode |
| `cad/kubit-frame/reference/*.stl` | Derived from third-party STEP models with unchecked licences. Regenerate with `tools/step_to_ref.py`. The committed preview PNGs may show these ghost models as renders |
| `cad/micro-quadcopter-unverified-prototype.zip` | Source unknown |
| esp-drone `build*/`, `sdkconfig*` (not `.defaults`), `managed_components/`, `dependencies.lock` | Generated |
| cfclient `RELEASE-VERSION` | Regenerated by the version script, so it stays modified and uncommitted |

The secrets scan found no credentials:
- The "key" and "token" hits were ESP-IDF object files, which are excluded.
- `CONFIG_WIFI_PASSWORD="12345678"` in the archived sdkconfigs is ESP-Drone's
  public default.
- The 11-digit number in the BOM docs is an AliExpress item ID.

## 7. Remaining changes

- Root: none. `git status` is clean.
- esp-drone: none. Only ignored build output remains.
- cfclient: `RELEASE-VERSION` (left uncommitted on purpose).
- Uploads: done 17 Nov 2026. esp-drone `kubit/main` is on the public fork,
  and root `main` is on the private `kubit-microdrone` repo. Nothing is pending.
  (Earlier: both uploads were waiting on the user's decision.)

## 8. Build and test results (run 17 Nov 2026 from this tree)

| Check | Result |
|---|---|
| `python3 esp-drone/tests/test_hw123_pipeline.py` | **Passed**: candidate, legacy-bench, legacy-board |
| `cc -std=c11 -Wall -Wextra -Werror … bench-tests/esp32-mpu6050/tests/test_candidate.c -lm` | **Passed**: report arithmetic, zero-payload rejection, signed decoding, raw gyro |
| `g++ -std=c++17 -Wall -Wextra -Werror … bench-tests/sg90-mega-travel/tests/console_test.cpp` | **Passed**: manual tester, range limits, stop, timeout |
| ESP-IDF motor-bench build from a fresh `--recurse-submodules` clone of GitHub (esp-drone `2c4fed2`, ESP-IDF v5.5, documented command) | **Passed** 17 Nov: 1251/1251 steps, `ESPDrone.bin` 0xd5730 bytes, 17 % of app partition free. Generated config confirmed ESPLANE_V1, motor pins 13/32/19/4, cap 30 %, run cap 5000 ms, serial stop on, 4 MB flash. Nothing flashed |
| Other esp-drone profiles (default, imu-bench, hw123-candidate) | **Not run** in this recovery |
| Intermediate esp-drone commits (`99cffd9`, `54e5f50`, `04f9926`) built on their own | **Not run** |
| Hardware | None. A host test is not a hardware result |

## 9. Known uncertainties

- Files that were edited in place appear only in their current version. Their
  earlier wording was not preserved, so it was not reconstructed. Examples are
  the BOM, the tracker and `docs/kubit-esp32.md`.
- The order of R07 (IMU fixture reviews) and R08 (SG90 tester) rests only on
  file modification times.
- The order within 2–7 Nov, for example slow mode versus the base bench
  code, cannot be recovered. It is covered by one commit.
- Root commits group work by milestone. They do not claim that each group was
  finished at one moment.
