# Testing Runout

Test meaningful behavior and important invariants. Choose tests by the failures they catch. Skip coverage targets and tests that repeat the implementation. A refactor that preserves behavior should rarely require changing a test.

When fixing a bug, reproduce it before the fix and repeat the check afterward. Keep a regression test when the risk and cost of recurrence justify maintaining it.

## Before opening a pull request

After [setting up the project](../README.md#run-locally), install Playwright and Chromium once for the offline test.

```sh
python3 -m venv target/browser
target/browser/bin/python -m pip install playwright==1.66.0
target/browser/bin/playwright install --only-shell chromium
```

From the repository root, run the native tests, build the static site, and check offline playback.

```sh
blood test --engine native
./target/blood-web build
target/browser/bin/python tests/offline.py
```

The browser test serves `target/dist` on a temporary local port. It disconnects Chromium after the page loads and before the first press of Play. The cue ball should travel toward the top cushion and finish on the marked target. The test also sets up a free shot with the mouse and keyboard, restores the cue ball after a scratch, and plays a stop shot while the 1 rolls into the pocket. On a simulated portrait phone, it loads all three [reference shots](../README.md#replay-the-reference-shots), replays reverse spin, and checks touch aiming and slow playback.

The phone test follows the cue ball to the bottom rail after contact with the 7 in the [7–8–9 pattern](../README.md#play-the-first-pattern). It then mirrors the 9, checks the sidespin on the gauge and in the table description, and plays all three shots. After each shot, it checks which balls remain and whether the cue ball stopped at the marked finish. Reloading the page still requires a connection.

## Choosing what to test

### Shot physics

Use [reference shots](PHYSICS.md) when you know what should happen at a particular setting. Keep the one- and two-tip diamond checks. A rebound can be symmetric and still fall a diamond short. Set the tolerance from the accuracy of the reference. The [pocket tests](../physics/pockets_tests.blood) cover both sides of a jaw clearance, where a small change in aim can turn a scratch into a rebound.

Check every input when the set is small and a single bad step matters. Keep all 200 increments in the [diamond check](../physics/diamond_tests.blood). Comparing each finish with the previous one catches a flat spot, a reversal, or a jump that sampling could miss. Check left against right at every step. A direct shot into each of the six pockets catches a misplaced opening.

Use [Blood’s generated property tests](https://github.com/anomalyco/blood/blob/v0.0.30/docs/guide/testing.md) when the combinations are too numerous to enumerate and the same rule applies across them. Retain the existing examples and add a property for left-right symmetry for [free shots](../physics/shot_tests.blood). A sign error on an angled rebound could pass the square diamond check and the fixed glancing shots.

Generate valid starting positions, aim angles, speeds, sidespin, and tip heights. Reflect the starting x coordinate about the centre line (`254 cm − x`), reverse the signs of aim and sidespin, and keep y, speed, and height fixed. Both shots should scratch or both stay on the table. Compare durations and sample the paths at matching times, including after rebounds. Allow for rounding when checking that the x coordinates sum to 254 cm and the y coordinates match.

Use a fixed seed with `verify.property`. Replay a failure and inspect the smallest case Blood finds. If it exposes a bug, keep the case as a regression test when it adds coverage beyond the existing examples.

### Controls, playback, and patterns

**Controls.** Use `web.TestApp` to play through a sequence of actions. For example, check that Resume continues from the paused position and Replay starts the same shot over. Use a browser for behavior that depends on the built site, such as the first shot offline.

**Motion and layout.** When a change affects playback, compare the shot with the [reference clips](references/README.md#shot-playback) at playing speed. Use slow motion to inspect contact and rebounds. For [table and control changes](DESIGN.md), check the whole table and try the controls with a keyboard on desktop and by touch on a portrait phone.

**Solver.** As the solver develops, use [paired layouts](SCENARIOS.md) to check how the recommendation changes. Move the 9 across the pocket line of the 8. When both routes are equally clear, the preferred side should switch. Allow different finishes that give the player the same useful angle. Avoid checking exact scores or entire trajectories.

## Shot input contracts

Use a [refinement type](https://github.com/anomalyco/blood/blob/v0.0.30/docs/guide/language.md) when several callers need the same guarantee about a value and can pass the checked value on. Keep `requires` for a rule specific to one operation or a relationship between arguments. Validate input before calling the function. A failed precondition can trap.

Keep the current [physics contracts](../physics/shot.blood) on `shoot` and `diamond_check`.

| Input | Physics limit | Reason to keep the check here |
| --- | --- | --- |
| Launch speed | Greater than 0 and at most 450 cm/s (4.50 m/s) | Only `shoot` accepts a launch speed from the caller. A ball in motion can slow to zero. |
| Diamond check spin | 0 to 2 tips | The drill takes the magnitude and the side separately. |
| Side and height | −2 to 2 tips each | Both use the same signed offset. Consider a shared type if another operation needs it. |

The [speed slider](../app/controls.blood) starts at 0.10 m/s (10 cm/s). A launch at 5 cm/s is valid in the simulation. Keep the slider limits in the controls. Reject malformed or out-of-range input before sending `Adjust` so the stroke, elapsed time, and playback state stay unchanged.

Blood 0.0.30 accepted all three `f64` bounds in a native test. Using `Type.check(value)` in the input handler returned `.None` for invalid values and let playback continue. Direct construction can trap.

With the [pinned blood-web version](../app/package.blood), deriving `web.Wire` for a struct with any of these refined fields failed because the field type had no `web.Wire` implementation. Keep `f64` in `State` and `Stroke`. Reconsider a migration when the type saves repeated checks and valid values can round-trip through the wire format while invalid values fail safely.
