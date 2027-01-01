# Runout

Runout is a personal 9-ball pattern solver for the browser. The goal is to open a random layout and watch one recommended runout, shot by shot. The choice of route depends on [how I play](docs/PLAYER.md).

This repository contains the project brief and a [guide to the visual references](docs/references/README.md).

## First experiment in Blood

Use [Blood](https://github.com/anomalyco/blood) to simulate a single shot in an offline browser. Let the player place the cue ball, optionally add an object ball, aim, set speed and spin, and play. Restore the starting positions on replay so the player can change one thing at a time.

Check the [reference shots](docs/PHYSICS.md) at normal speed and in slow motion. Try one tip of right spin, then two. Keep the aim and speed fixed. With a tip and a half, the cue ball should reach the opposite rail between the previous two points.

## First pattern

Once the motion feels right, let the solver choose a 7–8–9 runout. Play each shot from where the previous one left the cue ball. The leave on the 8 should make it clear how to get to the 9.

## Project brief

- [Vision](docs/VISION.md) describes the experience of watching a pattern.
- [Player](docs/PLAYER.md) explains which shots I trust and when that changes.
- [Position play](docs/POOL.md) defines a useful leave.
- [Shot motion](docs/PHYSICS.md) gives reference shots for judging playback.
- [Scenarios](docs/SCENARIOS.md) test how the pattern should change with the layout.
- [Design](docs/DESIGN.md) describes what needs to be visible on a desktop or phone.
