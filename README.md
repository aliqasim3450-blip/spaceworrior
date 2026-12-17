# Spaceworrior

Spaceworrior is a 2D arcade shooter made with Python and Pygame. You control a spaceship, stop enemy ships, collect health packs, build streaks, and fight bosses as the difficulty increases.✈️🛩️

This project was created by **Abdulla** while learning Python and Pygame game development. Building it helped me practice the game loop, keyboard input, classes, collision detection, lists, drawing shapes, and simple game mechanics.😏

## Features

- Three enemy types: Scout, Fighter, and Tank
- Boss battles every few score levels
- Health packs and health recovery
- Score, high score, kills, streak, and level tracking
- Double-shot at a streak of 10
- Menu, pause screen, and game-over screen
- Animated explosions, moving stars, and a scrolling planet

## Requirements

- Python 3
- Pygame

Install Pygame with:

```bash
pip install pygame
```

## How to Play

Open a terminal inside this project folder and run:

```bash
python spaceworrior.py
```

### Controls

| Action | Keys |
| --- | --- |
| Move | Arrow Keys or W/A/S/D |
| Shoot | Space |
| Pause or resume | P |
| Start or restart | Enter |
| Quit | Escape |

Avoid enemy ships and enemy bullets. Destroy enemies to earn points and increase your streak. A higher streak gives more points, and at a streak of 10 your ship fires two lasers at once.

The first boss appears at 500 points, and later bosses appear every 800 points. Defeating a boss gives bonus points and restores some health. The game becomes harder after each boss level.

## Enemy Guide

| Enemy | Health | Points |
| --- | ---: | ---: |
| Scout | 1 | 10 |
| Fighter | 3 | 25 |
| Tank | 6 | 50 |

## About the Developer

I am Abdulla, a Python and Pygame learner who enjoys making small games and learning how game systems work. I am continuing to improve my Python knowledge and want to build more organized and feature-rich projects in the future.
