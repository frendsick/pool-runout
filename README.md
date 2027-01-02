# Runout

Runout is a personal 9-ball pattern solver for the browser. The goal is to open a random layout and watch one recommended runout, shot by shot. The choice of route depends on [how I play](docs/PLAYER.md).

## Play the first pattern

Select 7–8–9 and press Play for each shot. The green ring marks where the cue ball will stop. When both balls finish moving, the next shot starts from that spot. Restore starting position takes you back to the 7.

On a desktop, watch the cue ball roll off the bottom rail towards the middle of the table. It approaches the [pocket line](docs/POOL.md#pocket-line) of the 8 from the left. With about 21° of cut, you can pot the 8 in the top side pocket and send the cue ball right for the 9.

Select Mirror the 9. Only the 9 moves in the starting layout. This time the solver plays the 7 with stun and a little left spin to cross the line. The 8 goes into the same pocket and the cue ball travels left.

The [solver](physics/pattern.blood) compares complete runouts using [my stroke preferences](docs/PLAYER.md#choosing-the-stroke). It tries direct pots with up to one cue ball rebound per shot and skips scratches and shots that would move a later ball.

The solver plays the 7 at the intended speed, then 5% softer and 5% harder. From each leave, it re-aims the 8 and tries the same three variations. It favours routes that still leave a useful angle and enough room for the next stroke, even when both speeds are off.

## Play the diamond check

Select Right and play a shot with one tip of sidespin. Try two tips, then select 1½ on the scale and play again. The cue ball should reach the opposite rail between the first two points. Select Left to mirror the [drill](docs/PHYSICS.md#sidespin-at-a-cushion).

Drag the slider or use the arrow keys to adjust sidespin in hundredths of a tip. Each change resets the cue ball. The aim stays square to the cushion and the launch speed stays at 1.65 m/s. Playback ends at the opposite rail so you can compare the contact point with the diamonds.

## Set up a free shot

Select Free shot. Drag the cue ball into position, then tap or click the cloth to aim. You can also use the arrow keys on each slider. X and Y follow the [table coordinates](docs/PHYSICS.md#setting-up-the-shots) even when the table turns on a phone. At 0° the cue points towards the top long rail. Positive angles turn clockwise.

Set the launch speed from 0.10 to 4.50 m/s in steps of 0.01 m/s. Side and Height move the tip mark in fractions of a tip. Positive values move it right and up, respectively. The gauge and tip mark show the initial stroke throughout playback.

The white line follows the centre of the ball. A green ring marks where it stops. An orange ring marks a scratch. Try a shot from X 77 cm and Y 58 cm at 1.00 m/s with both spin sliders at zero. Aim at 38° and the ball clips the near jaw of the top side pocket. At 41° it clears the jaw and drops in.

To check the rebound speed, set X to 50.2 cm, Y to 63.7 cm, Aim to 89°, and Speed to 4.50 m/s. Leave Side and Height at zero. The cue ball should hit the right rail, the left rail, and the right rail again. It stops about 30 cm from the last contact.

Select ¼× for slow motion. You can change playback speed while the ball moves. Pause and resume to inspect a rebound, or select Restore starting position to keep the stroke and change one setting. Replay repeats the shot from the start.

## Compare stun, follow, and draw

Select Contact, then Straight to set up the [straight shot](docs/PHYSICS.md#contact-and-roll). The cue ball starts at (127, 57) cm and the 1 at (127, 32) cm. The dashed line shows where the 1 will go.

Play the shot at 1.65 m/s with Height at −0.6 tips. The cue ball loses its backspin just as it hits the 1. It stops while the 1 rolls into the top side pocket. Try Height at +2 for follow and −2 for draw. Watch at ¼× to see the cue ball slow almost to a stop before it moves forward or back. With full follow on this line, the cue ball scratches.

Return Height to −0.6 tips. Move Cue Y to 47 cm for a shorter approach. The cue ball still has backspin at contact, so it draws back. At 100 cm it has time to develop forward roll.

To compare hit thickness, return Cue Y to 57 cm and aim at 0°. Drag the 1 or use Object X and Object Y. The sliders stop before the balls overlap. To move past the other ball, move clear on the other axis first.

These positions keep the distance to contact within a millimetre of the straight shot.

| Hit | X (cm) | Y (cm) |
| --- | ---: | ---: |
| Full | 127 | 32 |
| Three-quarter | 128.4 | 32.2 |
| Half | 129.9 | 32.8 |
| Quarter | 131.3 | 34 |

With a thinner hit, the 1 leaves more slowly and the cue ball keeps more of its speed. Try the half-ball hit with follow. The cue ball starts along the tangent and bends forward as the spin takes hold.

## Play a banana shot

In Contact, select Straight. Set Object Y to 9 cm, Cue X to 126.3 cm, and Cue Y to 45 cm. Keep Object X at 127 cm and Aim at 0°. Set Speed to 4.50 m/s and Height to +2 tips. Leave Side at zero.

Play at ¼×. The nearly full hit pots the 1 and leaves the cue ball moving slowly with plenty of topspin. Watch it bounce away from the top cushion, [curve back](docs/PHYSICS.md#spin-after-a-rebound), and touch the same cushion again. Repeat with Height at zero to see the difference.

## Replay the reference shots

Select Contact and choose a shot. Play it at normal speed first. Then select ¼× and Replay to watch the cue ball through contact and off the cushions.

- [Power follow](docs/references/power-follow.mp4) pots the 4. The cue ball nearly stops, picks up speed, and crosses into the left half of the table after two cushions. Raise Speed to 4.50 m/s. More topspin reaches the first cushion and the cue ball finishes in the right half.
- [Reverse spin](docs/references/reverse-spin.mp4) pots the 1. The cue ball checks off the bottom cushion and comes back a short way along nearly the same line.
- [Three rails](docs/references/three-rails.mp4) pots the 7. Right spin opens the first two rebounds and checks the third near the second diamond from the left.

To change one setting, select Restore starting position and adjust a slider. Select the shot name again to reload the original [setup](docs/PHYSICS.md#setting-up-the-shots).

## Run locally

Install [Blood 0.0.30](https://github.com/anomalyco/blood/releases/tag/v0.0.30) and put Clang and `wasm-ld` on your `PATH`. From the repository root, build the [blood-web CLI](https://github.com/anomalyco/blood-web/tree/3d09b9d3a2099c84f9745422fa05c2d1a091cdfa/pkg/web/cli) and fetch the dependencies while online.

```sh
git clone https://github.com/anomalyco/blood-web.git target/blood-web-src
git -C target/blood-web-src checkout --detach 3d09b9d3a2099c84f9745422fa05c2d1a091cdfa
(cd target/blood-web-src && blood build web.cli.main --release -o ../blood-web)
blood pkg fetch
```

Run `./target/blood-web dev` and open [Runout](http://127.0.0.1:3000/). The local server works without internet access.

For a [static build](http://127.0.0.1:8000/), serve `target/dist` with Python 3.

```sh
./target/blood-web build
python3 -m http.server 8000 --bind 127.0.0.1 --directory target/dist
```

To play on a phone on the same trusted network, replace `127.0.0.1` in the command and URL with the computer's local IP address. Once the page loads, you can disconnect and keep playing. Reconnect to the server to reload it.

## Test the shot

Run `blood test physics --engine native` to check the shot without a browser. The [diamond check](docs/references/diamond-check.mp4) sets the sideways displacement for a square approach. [Rebound speed](docs/PHYSICS.md#spin-after-a-rebound) accounts for the slide after impact. [Rolling resistance](docs/PHYSICS.md#rolling-resistance) comes from published pool measurements. On a glancing hit, the ball generally keeps more speed and spin for the next cushion. Try [running and check side](docs/PHYSICS.md#sidespin-at-a-cushion) on the same line to compare the rebounds.

At contact, the balls exchange the components of their velocities along the line between their centres. The model ignores friction between the balls. After a very slow repeat contact, both balls resume rolling to avoid a series of tiny impacts.

Run `blood test --engine native` to include the controls. See [Testing Runout](docs/TESTING.md) for the offline browser test and guidance on which tests to keep.

## Project brief

- [Vision](docs/VISION.md) describes the experience of watching a pattern.
- [Player](docs/PLAYER.md) explains which shots I trust and when that changes.
- [Position play](docs/POOL.md) defines a useful leave.
- [Shot motion](docs/PHYSICS.md) gives reference shots for judging playback.
- [Scenarios](docs/SCENARIOS.md) test how the pattern should change with the layout.
- [Design](docs/DESIGN.md) describes what needs to be visible on a desktop or phone.
- [Visual references](docs/references/README.md) show the table, controls, and shot playback.
