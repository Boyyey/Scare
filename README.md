# The Infinite Jungle

A 3D first-person psychological horror experience featuring an infinite procedurally generated jungle with Silent Hill-style fog.

## Concept

You find yourself in an endless, mist-shrouded jungle. There is no beginning, no end, no purpose. You simply wander through the dense fog, surrounded by twisted trees and ancient stones, with no destination and no escape.

The game is about **aimless existence** - the experience of being lost in an infinite wilderness with no meaning, no goals, and no resolution. It captures the feeling of isolation and existential dread that comes from wandering through a world that extends infinitely in all directions.

## Atmosphere

The game draws heavy inspiration from Silent Hill's iconic fog:

- **Dense, breathing fog** that obscures vision and creates claustrophobia
- **Twisted, dead trees** - oaks, pines, willows, and birches, all scorched and ancient
- **Ancient stones and rocks** covered in moss, scattered throughout the jungle
- **Dim. eerie lighting** simulating an overcast sky
- **Ambient sounds** of wind and distant, unidentifiable creatures
- **Infinite procedural generation** - the world never ends, never repeats

## Core Mechanics

### Infinite Procedural World
- The jungle is generated using Perlin noise for natural terrain
- Trees, rocks, and vegetation are procedurally placed
- Chunk-based loading system allows for truly infinite exploration
- World generates around you as you move, unloading distant areas

### Silent Hill-Style Fog
- Dense fog that limits visibility to create tension
- Breathing animation - fog density subtly pulses
- Color variations for atmospheric depth
- Fog layers for visual depth effect

### Procedural Vegetation
- Multiple tree types: dead oak, twisted pine, ancient willow, scorched birch
- Various rock formations: boulders, standing stones, rock piles, mossy stones
- Ground vegetation: dead leaves, ferns, ground cover
- All assets are procedurally generated using geometric shapes

### Atmospheric Lighting
- Dim ambient lighting for horror atmosphere
- Directional light simulating overcast sky
- Point lights scattered for depth
- Subtle flickering effects

### First-Person Exploration
- WASD movement
- Mouse look
- Jump capability
- No objectives, no markers, no guidance - just exploration

## Installation

### Requirements
- Python 3.8 or higher
- Ursina Engine 6.0.0 or higher
- noise 1.2.2 or higher (for Perlin noise)
- NumPy 1.24.0 or higher

### Setup

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the game:
```bash
python main.py
```

## Controls

- **WASD**: Move
- **Mouse**: Look around
- **Space**: Jump
- **ESC**: Exit the game
- **F**: Toggle fog (debugging)

## Technical Architecture

The game is built using Ursina Engine and consists of several interconnected systems:

### Core Systems

1. **Procedural Terrain System** (`src/systems/procedural_terrain.py`)
   - Generates infinite terrain using Perlin noise
   - Multi-octave noise for natural-looking hills and valleys
   - Chunk-based terrain mesh generation
   - Dynamic loading/unloading of terrain chunks

2. **Procedural Tree Generator** (`src/systems/procedural_trees.py`)
   - Creates multiple tree types using geometric shapes
   - Dead oak, twisted pine, ancient willow, scorched birch
   - Procedural branch generation
   - Dead leaves and moss details

3. **Procedural Rock Generator** (`src/systems/procedural_rocks.py`)
   - Generates various rock formations
   - Boulders, standing stones, rock piles, mossy stones
   - Surface detail and weathering effects
   - Moss and lichen coverage

4. **Fog System** (`src/systems/fog_system.py`)
   - Silent Hill-style dense fog
   - Breathing animation for atmospheric effect
   - Color variations for depth
   - Fog surge effects for horror moments

5. **Chunk Manager** (`src/systems/chunk_manager.py`)
   - Manages infinite world chunking
   - Loads chunks around player
   - Unloads distant chunks for performance
   - Coordinates terrain, trees, and rocks per chunk

6. **Vegetation System** (`src/systems/vegetation.py`)
   - Adds ground-level vegetation details
   - Dead leaves, ferns, ground cover
   - Dynamic loading based on player position
   - Performance-conscious entity management

7. **Lighting System** (`src/systems/lighting.py`)
   - Atmospheric horror lighting
   - Dim ambient and directional lights
   - Subtle flickering effects
   - Dynamic intensity control

8. **Audio System** (`src/systems/audio_system.py`)
   - Ambient audio management
   - Wind sounds and creature noises
   - Volume control and sound timing
   - Horror sound triggers

## Project Structure

```
Scare/
├── main.py                          # Main game entry point
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
├── LICENSE                          # MIT License
├── .gitignore                       # Git ignore file
└── src/
    ├── __init__.py                  # Package initialization
    ├── types.py                     # Shared type definitions
    └── systems/
        ├── procedural_terrain.py    # Terrain generation
        ├── procedural_trees.py      # Tree generation
        ├── procedural_rocks.py      # Rock generation
        ├── fog_system.py            # Fog effects
        ├── chunk_manager.py         # World chunking
        ├── vegetation.py            # Ground vegetation
        ├── lighting.py              # Atmospheric lighting
        └── audio_system.py          # Audio management
```

## Philosophical Foundation

This game explores several philosophical concepts:

### Infinite Existence
The world extends infinitely in all directions. There is no edge, no boundary, no escape. This mirrors the philosophical concept of infinite space and the existential dread of being lost in an endless void.

### Aimless Wandering
Without objectives or goals, the player experiences pure existence. There is no purpose to the wandering, no destination to reach. This creates a meditation on the nature of purposeless existence.

### Isolation and Solitude
The dense fog and endless jungle create profound isolation. Even if there were other entities, the fog would obscure them. The player is truly alone in an infinite wilderness.

### The Uncanny Valley of Nature
The trees are twisted and dead, the rocks ancient and moss-covered. The jungle feels familiar yet wrong - natural but unsettling. This creates an uncanny atmosphere where nature itself becomes threatening.

## Design Philosophy

The design prioritizes:

1. **Atmosphere Over Gameplay**
   - No objectives, no puzzles, no enemies
   - The experience itself is the content
   - Dread comes from environment, not threats

2. **Infinite Exploration**
   - The world never ends
   - Procedural generation ensures variety
   - No two areas are exactly alike

3. **Silent Hill Inspiration**
   - Dense fog as primary horror element
   - What you can't see is more terrifying than what you can
   - Environmental storytelling over explicit narrative

4. **Minimalist Approach**
   - No UI, no HUD, no markers
   - Pure immersion in the environment
   - The player must navigate by sight alone

## Performance Considerations

The game uses several optimization techniques:

- **Chunk-based loading**: Only loads terrain and objects near the player
- **Dynamic unloading**: Removes distant chunks to free memory
- **Procedural generation**: Uses efficient noise algorithms
- **Entity pooling**: Limits vegetation count for performance
- **LOD system**: (Future implementation) Level of detail for distant objects

## Credits

Developed as an exploration of existential horror and atmospheric dread in an infinite procedural environment.

**Author**: AmirHosseinRasti

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Notes

This game is designed to be an atmospheric, meditative horror experience. It may induce feelings of isolation, existential dread, or unease in some players.

The game has no traditional goals, narrative, enemies, or resolution. It is purely an experience of wandering through an endless, fog-shrouded jungle.

**Play at your own discretion.**
