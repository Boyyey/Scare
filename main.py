"""
The Infinite Jungle - A 3D First-Person Psychological Horror Experience
An infinite procedurally generated jungle with Silent Hill-style fog.
The purpose is aimless wandering through an endless, mist-shrouded wilderness.
"""

from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
import math
from noise import pnoise2
import numpy as np

# Import procedural generation systems
from src.systems.procedural_terrain import ProceduralTerrain
from src.systems.procedural_trees import ProceduralTreeGenerator
from src.systems.procedural_rocks import ProceduralRockGenerator
from src.systems.fog_system import FogSystem
from src.systems.chunk_manager import ChunkManager
from src.systems.vegetation import VegetationSystem
from src.systems.lighting import LightingSystem
from src.systems.audio_system import AudioSystem


app = Ursina()

# Window setup
window.title = "The Infinite Jungle"
window.borderless = False
window.fullscreen = False
window.exit_button.visible = False
window.fps_counter.enabled = False

# Silent Hill-style fog settings
scene.fog_color = color.rgb(180, 180, 190)
scene.fog_density = 0.02
scene.fog_density = 0.015  # Dense fog for Silent Hill effect


class InfiniteJungleGame(Entity):
    """
    Main game class for the infinite jungle experience.
    """
    
    def __init__(self):
        super().__init__()
        
        # Initialize systems
        self.terrain_system = ProceduralTerrain()
        self.tree_generator = ProceduralTreeGenerator()
        self.rock_generator = ProceduralRockGenerator()
        self.fog_system = FogSystem()
        self.chunk_manager = ChunkManager(self.terrain_system, self.tree_generator, self.rock_generator)
        self.vegetation = VegetationSystem()
        self.lighting_system = LightingSystem()
        self.audio_system = AudioSystem()
        
        # Player setup
        self.player = FirstPersonController()
        self.player.cursor.visible = False
        self.player.gravity = 0.5
        self.player.speed = 4
        self.player.jump_height = 1.5
        
        # Initial player position
        self.player.position = (0, 10, 0)
        
        # World parameters
        self.chunk_size = 50
        self.render_distance = 3  # Number of chunks to render in each direction
        self.terrain_scale = 0.02
        self.terrain_height = 8
        
        # Atmospheric parameters
        self.base_fog_density = 0.015
        self.fog_variation = 0.005
        self.fog_phase = 0
        self.lighting_phase = 0
        
        # Ambient audio
        self.ambient_sound = None
        
        # Initialize starting chunks
        self.initialize_world()
        
        # Setup lighting
        self.setup_lighting()
        
        # Start fog animation
        self.animate_fog()
        
        # Start chunk loading
        self.load_chunks()
    
    def initialize_world(self):
        """Initialize the starting area of the world."""
        # Generate initial chunks around player
        for x in range(-self.render_distance, self.render_distance + 1):
            for z in range(-self.render_distance, self.render_distance + 1):
                self.chunk_manager.load_chunk(x, z)
    
    def setup_lighting(self):
        """Setup atmospheric lighting."""
        # Lighting is now handled by the LightingSystem
        pass
    
    def animate_fog(self):
        """Animate fog density for breathing effect."""
        self.fog_phase += time.dt * 0.5
        fog_density = self.base_fog_density + math.sin(self.fog_phase) * self.fog_variation
        scene.fog_density = fog_density
        
        # Also animate fog color slightly
        color_variation = math.sin(self.fog_phase * 0.7) * 5
        scene.fog_color = color.rgb(
            180 + color_variation,
            180 + color_variation,
            190 + color_variation
        )
    
    def load_chunks(self):
        """Load chunks based on player position."""
        player_chunk_x = int(self.player.x // self.chunk_size)
        player_chunk_z = int(self.player.z // self.chunk_size)
        
        # Load chunks around player
        for x in range(player_chunk_x - self.render_distance, 
                      player_chunk_x + self.render_distance + 1):
            for z in range(player_chunk_z - self.render_distance, 
                          player_chunk_z + self.render_distance + 1):
                if not self.chunk_manager.is_chunk_loaded(x, z):
                    self.chunk_manager.load_chunk(x, z)
        
        # Unload distant chunks
        self.chunk_manager.unload_distant_chunks(
            player_chunk_x, player_chunk_z, 
            self.render_distance + 1
        )
    
    def update(self):
        """Update game state each frame."""
        # Update player position on terrain
        ground_height = self.terrain_system.get_height_at(
            self.player.x, 
            self.player.z
        )
        
        # Keep player above ground
        if self.player.y < ground_height + 2:
            self.player.y = ground_height + 2
        
        # Update fog animation
        self.animate_fog()
        
        # Load/unload chunks
        self.load_chunks()
        
        # Update vegetation
        self.vegetation.update(self.player.position)
        
        # Update fog system
        self.fog_system.update(time.dt)
        
        # Update lighting system
        self.lighting_system.update(time.dt)
        
        # Update audio system
        self.audio_system.update(time.dt)
    
    def input(self, key):
        """Handle input."""
        if key == 'escape':
            application.quit()
        
        if key == 'f':
            # Toggle fog for debugging
            scene.fog_density = 0 if scene.fog_density > 0 else self.base_fog_density


def main():
    """Main entry point."""
    game = InfiniteJungleGame()
    
    # Skybox - overcast grey sky
    Sky(texture=None, color=color.rgb(100, 100, 110))
    
    # Ground plane for reference (will be replaced by terrain)
    ground = Entity(
        model='plane',
        scale=(1000, 1, 1000),
        color=color.rgb(30, 25, 20),
        texture='grass',
        texture_scale=(50, 50),
        collider='box'
    )
    
    app.run()


if __name__ == "__main__":
    main()
