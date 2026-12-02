# Pygame RPG Framework

A modular 2D RPG framework built with **Python** and **Pygame**, focused on game systems, object-oriented architecture, entity behavior, collision handling, camera control, and combat mechanics.

## Overview

This project is the foundation of a 2D RPG game developed as an engineering-oriented framework. Its architecture separates entities, world management, rendering, and combat systems into independent modules.

The current implementation includes a playable prototype with player movement, enemy behavior, weapon mechanics, projectile handling, and a tile-based arena.

## Features

- **Entity System:** Shared entity and character abstractions with health, attack, defense, damage, healing, and death handling.
- **Player Movement:** Vector-based directional movement with normalized diagonal speed.
- **Collision System:** Axis-separated rectangular collision detection against environmental obstacles and other entities.
- **Camera System:** Camera tracking the player with world-to-screen offset.
- **Rendering:** Depth-based sprite ordering, health bars, and weapon visualization.
- **Enemy Behavior:** Basic player detection, pursuit, obstacle collision, and cooldown-based attacks.
- **Combat System:** Weapon abstraction with melee and ranged implementations.
- **Sword:** Directional attacks with timed active frames and hit detection.
- **Bow and Projectiles:** Directional projectiles with configurable speed, damage, range, and collision handling.
- **Tile-based World:** Map construction from a grid-based level layout.

## Project Structure

```text
Pygame-RPG-Framework/
├── game/
│   ├── entities/
│   │   ├── character.py
│   │   ├── enemy.py
│   │   ├── entity.py
│   │   └── player.py
│   ├── rendering/
│   │   ├── camera.py
│   │   └── health_bar.py
│   ├── weapons/
│   │   ├── bow.py
│   │   ├── projectile.py
│   │   ├── sword.py
│   │   └── weapon.py
│   ├── world/
│   │   ├── level.py
│   │   └── tile.py
│   ├── game.py
│   └── settings.py
├── main.py
└── README.md
```

## Controls

| Key | Action |
|---|---|
| Arrow keys | Move the player |
| J | Attack |
| 1 | Equip sword |
| 2 | Equip bow |

## Requirements

- Python 3
- Pygame

Install the dependency:

```bash
python -m pip install pygame
```

## Running the Project

Clone the repository:

```bash
git clone https://github.com/CodeVortex-96/Pygame-RPG-Framework.git
cd Pygame-RPG-Framework
```

Run the game:

```bash
python main.py
```

## Development Status

The project is under active development. The current stage focuses on establishing the core architecture and implementing the fundamental gameplay systems.

Planned areas of development include expanded combat mechanics, more advanced enemy behavior, improved world management, and additional gameplay systems.

## Technologies

- Python
- Pygame
- Object-Oriented Programming
- Vector Mathematics
- 2D Collision Detection

---

Developed by **[CodeVortex-96](https://github.com/CodeVortex-96)**.
