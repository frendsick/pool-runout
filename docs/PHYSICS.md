# Judging shot motion

Watch the shot at playing speed first. Use slow motion to check the cue ball just after contact and just after a cushion. Compare with real shots at similar angles and speeds. The [reference clips](references/README.md) show simulated motion. Table conditions and the spin that reaches the rail will affect the result.

## Setting up the shots

Select Diamond check for the square rebound. For the other three shots, select Contact and choose Power follow, Reverse spin, or Three rails. Select Straight to return to the [contact drill](#contact-and-roll).

Use a 254 cm by 127 cm playing surface. One diamond is 31.75 cm. Each pair of coordinates gives the ball centre in centimetres, measured right from the left cushion nose and down from the top cushion nose. The top rail is a long rail.

The opening frames of each clip give approximate positions and launch speeds. Power follow uses 2.85 m/s instead of the estimated 2.70 m/s to keep the pace after two cushions on slower cloth. Use the tip mark in each clip to match the stroke. Adjust the aim for the actual pocket opening. A small difference in the final position is fine.

| Shot | Cue ball | Object ball | Target | Initial cue ball speed |
| --- | --- | --- | --- | --- |
| Square rebound | (158.75, 89) | None | First diamond right of the top side pocket | 1.65 m/s |
| Power follow | (201.7, 39.2) | 4 at (218.3, 28) | Top-right corner | 2.85 m/s |
| Three rails with right spin | (210, 14) | 7 at (239.6, 12) | Top-right corner | 3.10 m/s |
| Reverse spin | (25.4, 40.6) | 1 at (73.7, 35.6) | Top side pocket | 2.40 m/s |

## Contact and roll

For a separate straight-shot drill, put the object ball at (127, 32) and the cue ball at (127, 57). Aim at the top side pocket. Start with stun at impact. Repeat at the same launch speed with enough top or bottom to produce follow or draw.

With stun, the cue ball should stop on a full hit. With follow or draw, it should almost stop before the remaining spin moves it forward or back. A visible pause of fixed length would look artificial.

Cut the object ball slightly. The cue ball should first move along the tangent, perpendicular to the object ball's departure. As the spin takes hold, the path bends. Strong follow can make the cue ball gain speed while it is still sliding. Once rolling, it should slow visibly and come to rest.

Compare full, three-quarter, half, and quarter-ball hits at the same approach speed with stun at impact. The fuller the hit, the faster the object ball should leave and the less speed the cue ball should retain. I picture a half-ball hit as an even split when planning a shot. Use that as a playing cue only.

## Sidespin at a cushion

Start with the square rebound setup. Aim perpendicular to the top rail. Keep the starting point and speed fixed. Watch where the cue ball reaches the opposite long rail relative to the line straight back.

| Tip position | Approximate displacement |
| --- | --- |
| Centre | Straight back |
| One tip right | One diamond right |
| Two tips right, close to maximum | Two diamonds right |

Mirror the setup at (95.25, 89) and repeat with left spin. Expect the same distances to the left. At more glancing angles, compare against the same shot without side. The added deflection should diminish.

An angled shot can check slightly even with Side at zero. As the ball slides against the cushion, friction slows it along the rail and gives it sidespin. This applies to the cue ball and the object ball. On a grazing hit, the cushion has less grip, so the ball generally keeps more speed and spin for the next rail.

Add running side until the surface stops slipping along the cushion. The rebound can still be wider than the mirror angle because the cushion absorbs some of the speed perpendicular to it. With more running side, the ball can gain speed along the rail. Check side takes speed off the ball. On a steep approach, strong check side can send the cue ball back along nearly the same path.

## Shots to watch at full speed

**Power follow.** Pot the 4 with strong topspin and no side. Look for a brief move along the tangent before the cue ball accelerates forward. It should reach the right rail, then the top rail, and roll back into the left half of the table. Try 3.50 m/s from the same position to reach the left cushion.

**Three rails with right spin.** Cut the ball into the top-right corner with stun and plenty of right. The cue ball should run off the right rail and then the bottom rail. Aim to reach the top rail near the second diamond from the left. The remaining right spin now checks the rebound. The ball should slow and travel a short distance down and left.

**Reverse spin.** Pot the 1 with bottom right. Watch the cue ball approach the bottom rail almost squarely. The right spin should check the rebound enough for the cue ball to travel a short way back along nearly the same path.

Most rebounds should look straight. A hard, steep first rebound can leave the cue ball spinning briefly against its new direction. Look for some speed loss and at most a small curve as it regains roll.

## Rolling resistance

Runout uses relatively slow cloth. The cue ball and object balls decelerate at 0.157 m/s² once they roll without slipping. [Mathavan, Jackson, and Parkin](https://doi.org/10.1119/1.3157159) report Marlow’s pool measurements of 0.011 to 0.024 times gravity. The setting uses the mean, 0.016 × 9.81 m/s². The authors question the precision of Marlow’s stopwatch measurements and do not specify his cloth.

For an initial rolling speed `v` and deceleration `a`, time to rest is `v / a` and distance is `v² / (2a)`. At 0.628 m/s a ball rolls 125.6 cm in 4 seconds. Both distance and time drop by about 15% from the previous 0.133 m/s² estimate. Sliding friction stays the same.

The [solver](../physics/pattern.blood) still tries six speeds. To keep similar rolling distances, we multiplied the previous speeds by `√(0.157 / 0.133)` and rounded to the nearest 0.05 m/s. At the old speeds the cue ball finished on the same side of the 8 in both [7–8–9 layouts](../README.md#play-the-first-pattern).

## Speeds in a professional match

[Zhang and colleagues](https://zhengwang125.github.io/paper/SDM_Supplementary.pdf) tracked the balls in [Joshua Filler vs Jayson Shaw](https://drive.google.com/drive/folders/1GCjkNLsLHtsB7t8Di7oCStUojEzMYzW5) at the 2019 International 9-Ball Open. The [event used 9-foot Diamond tables with Simonis 860 cloth](https://www.azbilliards.com/2019-international-9-ball-open-details/). The shot types below are estimates from the paths after contact. The tracks do not record spin.

| Shot | Round and object ball | Initial separation | Cue ball samples | Travel | Estimated launch speed |
| --- | --- | ---: | --- | ---: | ---: |
| Stun | 7, ball 7 | 25 cm | 1–3 | 14.34 cm | 2.2 m/s |
| Draw | 5, ball 6 | 26 cm | 1–4 | 15.75 cm | 1.6 m/s |
| Follow | 8, ball 8 | 45 cm | 2–5 | 14.11 cm | 1.4 m/s |
| Two rails | 2, ball 5 | 49 cm | 1–4 | 29.35 cm | 2.9 m/s |
| Hard draw | 4, ball 7 | 75 cm | 2–5 | 44.34 cm | 4.4 m/s |

Count the first position in each `cue ball.xml` as sample 0. One unit on the 200 by 100 grid represents 1.27 cm. Separation is the distance between the initial ball centres. The timestamps give about 30 frames per second. For speed in m/s, multiply the distance in metres by 30 and divide by the number of frame intervals. These short averages just after launch are sensitive to tracking errors.

The 0.10 to 4.50 m/s range includes the hard draw and reaches the top of [Dave Alciatore’s power shot range](https://drdavepoolinfo.com/faq/speed/typical/). In Straight, the cue ball starts 25 cm from the 1. At 1.65 m/s, a tip height of −0.6 gives stun and −2 gives draw. Power follow needs more pace than the follow above to cross the table after two cushions. Three rails at 3.10 m/s is close to the two-rail example. The angles and distances differ.

The match also shows how much roll can vary. On the hard draw the cue ball travelled 83.7 cm in 1.93 seconds before the rail (samples 18–76). On the shorter draw it travelled 87.4 cm in 5.00 seconds as it came to rest (samples 30–180). Fitting a quadratic to distance from the first point against elapsed time in each interval gives starting speeds of 0.57 and 0.34 m/s and decelerations of 0.139 and 0.067 m/s² respectively. Both estimates are below the setting for slow cloth. Tracking and perspective errors may contribute to the difference.

## How the model estimates cushion slip

The cushion nose sits above the ball centre, so follow and draw affect slip too. The [rebound calculation](../physics/shot.blood) uses the surface velocity in [Mathavan, Jackson, and Parkin, equation 12a](https://drdavepoolinfo.com/physics_articles/Mathavan_IMechE_2010.pdf#page=4). The nose height is 64% of the ball diameter, within the [WPA range](https://wpapool.com/wp-content/uploads/2024/01/RECOMMENDED-EQUIPMENT-SPECIFICATIONS.pdf#page=3). At that height, a ball rolling at 0.60 m/s along the rail needs 0.80 m/s of running side at its equator to cancel slip.

The model estimates the impulse from slip and the angle of approach. The same impulse changes the ball’s speed along the rail and its sidespin. The diamond check sets the loss of speed on a square hit and the limit on how much speed the cushion can transfer. Reverse spin and Three rails set the extra speed loss on a check and during the slide after a rebound with excess running side. These are fits to the simulated clips.

A ball that grazes a cushion while sliding keeps most of its slide along the rail. If the estimated rebound would add kinetic energy, the model scales down the outgoing speed and spin together. It holds sidespin constant between cushions and ignores cushion deformation.
