# Battleship (Sea Battle)

A classic Battleship game in Python with a modern GUI (CustomTkinter), a bot
opponent, and local network multiplayer.

![Python](https://img.shields.io/badge/Python-3.13+-3776AB?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter-1f6feb)
![Logging](https://img.shields.io/badge/logging-IceCream-yellow)

## Demo

### 1. Placing ships
<!-- placeholder: assets/01-placement.gif -->
![Placing ships](assets/01-placement.gif)

### 2. Playing against the bot
<!-- placeholder: assets/02-bot-game.gif -->
![Playing against the bot](assets/02-bot-game.gif)

### 3. Network multiplayer (PvP)
<!-- placeholder: assets/03-network.gif -->
![Network multiplayer](assets/03-network.gif)

### 4. Settings
<!-- placeholder: assets/04-settings.png -->
![Settings](assets/04-settings.png)

## Features

- Classic Battleship on two 10x10 boards
- Bot opponent built as a finite state machine (checkerboard search + ship hunting)
- TCP multiplayer: create/join a lobby, exchange maps and moves
- Easy ship placement: hover preview, rotate, random map
- Right-click cell marking and auto-marking around sunk ships
- Light/dark theme (follows the system)
- Adjustable bot delay and in-app log viewer
- IceCream debugging/logging to `app.log`

## Installation and run

Requires Python 3.13+.

```bash
# 1. Install dependencies
uv sync

# 2. Launch the game
uv run main.py
```

Without uv:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install customtkinter icecream
python main.py
```

## How to play

1. Pick a ship in the right panel and hover over your board to see the preview.
2. Press `R` to rotate the ship.
3. Click the board to place it (or press **Load random map**).
4. Press **Play** and shoot at the enemy board.
5. Right-click marks a cell (`×`); **Mark all** marks cells around sunk ships.

Fleet:

| Type        | Length | Count |
|-------------|--------|-------|
| Patrol boat | 1      | 4     |
| Destroyer   | 2      | 3     |
| Cruiser     | 3      | 2     |
| Battleship  | 4      | 1     |

## Network play

Select opponent **User**. On one machine click **Create lobby**, on the other —
**Connect lobby** (connection at `127.0.0.1:12345`). Players exchange ship maps and
moves with ACK confirmation.

## Project structure

```
coursework/
├── main.py                  # entry point, app window, first-run instructions
└── core/
    ├── battleship.py        # board, game loop, settings window
    ├── bot.py               # bot opponent (finite state machine)
    ├── ship_container.py    # cells, ships, placement, ship selector
    ├── socket.py            # network play (TCP lobby)
    ├── socket_words.py      # nautical terms dictionary
    ├── spinbox.py           # Spinbox widget
    ├── tools.py             # helper functions
    └── colors.py            # color palette
```

## Tech stack

- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) — modern GUI
- [IceCream](https://github.com/gruns/icecream) — debugging and logging
- [uv](https://github.com/astral-sh/uv) — dependency management
