# Bowling Simulation Engine

This project implements the ORF 401 bowling simulation assignment as a deterministic Python web service. The same `mode`, `skill`, and `seed` always produce the same output.

## What it supports

- `mode=frame`: simulates exactly one frame and returns JSON
- `mode=game`: simulates a full 10-frame game and returns JSON
- `mode=viz`: renders a human-readable HTML visualization using the same engine

## Run locally

```bash
python3 app.py
```

The server starts at `http://127.0.0.1:8000`.

## Example URLs

```text
http://127.0.0.1:8000?mode=frame&skill=0.75&seed=42&isLastFrame=0
http://127.0.0.1:8000?mode=frame&skill=0.75&seed=42&isLastFrame=1
http://127.0.0.1:8000?mode=game&skill=0.75&seed=42
http://127.0.0.1:8000?mode=viz&skill=0.75&seed=42
http://127.0.0.1:8000?mode=viz&skill=0.75&seed=42&view=frame&isLastFrame=1
```

## API notes

- `skill` must be a float in `[0, 1]`
- `seed` must be an integer
- `isLastFrame` is required for `mode=frame`
- `view=frame|game` is optional for `mode=viz` and defaults to `game`

## Deploy on Vercel

This repo now includes a Vercel function entrypoint at `api/index.py` and a `vercel.json` rewrite so the root URL behaves like the assignment expects.

After deployment, your public URL will work like:

```text
https://your-project.vercel.app?mode=game&skill=0.75&seed=42
https://your-project.vercel.app?mode=frame&skill=0.75&seed=42&isLastFrame=1
https://your-project.vercel.app?mode=viz&skill=0.75&seed=42
```
