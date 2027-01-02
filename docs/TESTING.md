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

The browser test serves `target/dist` on a temporary local port. It disconnects Chromium after the page loads and before the first press of Play. The cue ball should travel toward the top cushion and finish on the marked target. The test also sets up a free shot with the mouse and keyboard, restores the cue ball after a scratch, and checks touch aiming and slow playback on a simulated portrait phone. Reloading the page still requires a connection.

## Choosing what to test

**Physics.** Check [reference shots](PHYSICS.md) within a tolerance that reflects the accuracy of the reference. Check relationships across inputs. In the diamond check, each step on the slider should move the finish farther from the line straight back. Switching sides should mirror the path.

**Controls.** Use `web.TestApp` to play through a sequence of actions. For example, check that Resume continues from the paused position and Replay starts the same shot over. Use a browser for behavior that depends on the built site, such as the first shot offline.

**Motion and layout.** When a change affects playback, compare the shot with the [reference clips](references/README.md#shot-playback) at playing speed. Use slow motion to inspect contact and rebounds. For [table and control changes](DESIGN.md), check the whole table and try the controls with a keyboard on desktop and by touch on a portrait phone.

**Solver.** As the solver develops, use [paired layouts](SCENARIOS.md) to check how the recommendation changes. Move the 9 across the pocket line of the 8. When both routes are equally clear, the preferred side should switch. Allow different finishes that give the player the same useful angle. Avoid checking exact scores or entire trajectories.
