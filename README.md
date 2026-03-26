# UnPotty & Potty Python Game (Kid-Friendly Edition)

This project is a **safe, non-graphic, kid-friendly potty training mini-game collection** built with Python + Pygame.

It focuses on:
- Listening to body signals ("tummy feels full")
- Going to the potty in time
- Handwashing habits
- Positive reinforcement ("Great job, you did it!")

## Safety Note
This game intentionally avoids graphic body details and uses supportive, age-appropriate language.

## Features
- Three mini games:
  1. **Feeling Meter**: Recognize when it's potty time.
  2. **Potty Dash**: Help the character reach the potty before the timer runs out.
  3. **Clean Hands**: Complete a short handwashing sequence.
- Simple generated sound effects (beeps/chimes) without external audio files.
- Reusable sprite drawing helpers (no external images required).
- Encouraging completion screen and replay support.

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python main.py
```

## Controls
- **Arrow keys**: move in Potty Dash
- **Space**: confirm or continue
- **R**: replay after completion
- **Esc**: quit

## Project Layout
- `main.py` – game entry point
- `potty_game/game.py` – scene flow and mini-game logic
- `potty_game/sprites.py` – procedural sprite drawing
- `potty_game/audio.py` – generated tones and success chimes
- `potty_game/constants.py` – colors, timings, labels

## Future Ideas
- Multiple character options
- Unlockable sticker rewards
- Accessibility mode with larger text and slower timers
