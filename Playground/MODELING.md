# Bowling Simulation Engine Write-Up

## Overview

The engine is designed to be deterministic, legal under bowling rules, and simple enough to explain. Every simulation begins by seeding one random number generator exactly once. All rolls for that request are drawn from that single seeded stream, so repeated calls with the same inputs produce identical results.

## Skill Model

The assignment asks for a coherent mapping from `skill` in `[0, 1]` to bowling performance. I modeled this through roll accuracy rather than hard-coded strike tables.

- On the first ball of a frame, the player gets a base accuracy of `0.32 + 0.60 * skill^0.9`, with a small seeded lane variation.
- On follow-up balls, the player gets a slightly different accuracy of `0.36 + 0.52 * skill + ease_bonus`, where `ease_bonus` increases when fewer pins remain.
- Each standing pin is then knocked down independently using that roll-specific accuracy.

This creates a natural relationship between skill and outcomes:

- High-skill bowlers are much more likely to throw strikes because they have a high first-ball accuracy against all 10 pins.
- Medium-skill bowlers often leave makeable spares and convert them at better rates than low-skill bowlers.
- Low-skill bowlers tend to scatter fewer pins on the first roll and miss more spare attempts.

## Randomness and Seeds

The engine uses Python's `random.Random(seed)` and never re-seeds inside a frame or game. That matters because re-seeding per frame would accidentally produce repeated frame patterns. Instead, the simulation uses one seeded random stream and consumes values in sequence.

This makes the engine useful for:

- reproducibility
- tournament comparisons
- estimating distributions over many calls
- debugging and grading

## Rule Handling

The engine follows standard bowling constraints:

- Frames 1 through 9 allow either one roll for a strike or two rolls otherwise.
- Frames 1 through 9 never exceed 10 pins total.
- The 10th frame allows a third roll only if the bowler earns it with a strike or spare.
- Full-game scoring uses official strike and spare bonuses.
- Frame mode intentionally does not report `frame_score` for frames 1 through 9 because bonus rolls depend on later frames.

## Design Choices

I kept the implementation dependency-free and used a standard-library WSGI app so the project is easy to run and easy to deploy. I also separated simulation logic from output formatting:

- `simulate_frame` handles legal bowling-frame generation
- `simulate_game` handles 10-frame sequencing and scoring
- `render_viz` presents the same results in a human-readable format

That separation mirrors the project brief's distinction between the simulation engine and presentation layer.

## Assumptions

- The assignment did not prescribe a specific probability model, so I used a per-pin accuracy model with small seeded variation.
- The visualization mode defaults to a full-game scoreboard, but it also supports `view=frame` for a single-frame display.
- JSON responses may include extra fields such as `rolls` as long as required fields are present.

## Additional Features

- Input validation with helpful JSON errors
- HTML scoreboard visualization for game mode
- Optional frame visualization in `viz` mode
