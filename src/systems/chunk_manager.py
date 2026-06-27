"""
Chunk Manager
Manages infinite world chunking for procedural terrain and objects.
"""

from ursina import *
import random
import math


class ChunkManager:
    """
    Manages loading and unloading of world chunks based on player position.
    Handles terrain, trees, rocks, and vegetation per chunk.
    """
    
    def __init__(self, terrain_system, tree_generator, rock_generator):
        self.terrain_system = terrain_system
        self.tree_generator = tree_generator
        self.rock_generator = rock_generator
        
        # Chunk storage
        self.loaded_chunks = {}
        self.chunk_size = 50
        
        # Object density parameters
        self.tree_density = 0.015
        self.rock_density = 0.008
        
        # Chunk entity storage
        self.chunk_entities = {}
        
    def get_chunk_key(self, chunk_x: int, chunk_z: int) -> str:
        """Get a unique key for a chunk."""
        return f"{chunk_x}_{chunk_z}"
    
    def is_chunk_loaded(self, chunk_x: int, chunk_z: int) -> bool:
        """Check if a chunk is already loaded."""
        return self.get_chunk_key(chunk_x, chunk_z) in self.loaded_chunks
    
    def load_chunk(self, chunk_x: int, chunk_z: int):
        """Load a chunk with terrain and objects."""
        key = self.get_chunk_key(chunk_x, chunk_z)
        
        if key in self.loaded_chunks:
            return
        
        # Calculate chunk world position
        world_x = chunk_x * self.chunk_size
        world_z = chunk_z * self.chunk_size
        
        # Generate terrain
        terrain_entity = self.terrain_system.load_chunk(chunk_x, chunk_z)
        
        # Store chunk data
        self.loaded_chunks[key] = {
            'terrain': terrain_entity,
            'trees': [],
            'rocks': [],
            'position': (world_x, world_z)
        }
        
        # Generate objects in chunk
        self.generate_chunk_objects(chunk_x, chunk_z, world_x, world_z)
    
    def generate_chunk_objects(self, chunk_x: int, chunk_z: int, world_x: float, world_z: float):
        """Generate trees and rocks for a chunk."""
        key = self.get_chunk_key(chunk_x, chunk_z)
        
        # Use chunk coordinates as seed for reproducibility
        random.seed(hash(key))
        
        # Calculate chunk area
        chunk_area = self.chunk_size * self.chunk_size
        
        # Generate trees
        tree_count = int(chunk_area * self.tree_density)
        for _ in range(tree_count):
            # Random position within chunk
            local_x = random.uniform(0, self.chunk_size)
            local_z = random.uniform(0, self.chunk_size)
            
            world_pos_x = world_x + local_x
            world_pos_z = world_z + local_z
            
            # Get terrain height at this position
            ground_height = self.terrain_system.get_height_at(world_pos_x, world_pos_z)
            
            # Create tree
            tree = self.tree_generator.generate_tree(
                Vec3(world_pos_x, ground_height, world_pos_z)
            )
            
            self.loaded_chunks[key]['trees'].append(tree)
        
        # Generate rocks
        rock_count = int(chunk_area * self.rock_density)
        for _ in range(rock_count):
            # Random position within chunk
            local_x = random.uniform(0, self.chunk_size)
            local_z = random.uniform(0, self.chunk_size)
            
            world_pos_x = world_x + local_x
            world_pos_z = world_z + local_z
            
            # Get terrain height at this position
            ground_height = self.terrain_system.get_height_at(world_pos_x, world_pos_z)
            
            # Create rock
            rock = self.rock_generator.generate_rock(
                Vec3(world_pos_x, ground_height, world_pos_z)
            )
            
            self.loaded_chunks[key]['rocks'].append(rock)
        
        # Reset random seed
        random.seed()
    
    def unload_chunk(self, chunk_x: int, chunk_z: int):
        """Unload a chunk and its objects."""
        key = self.get_chunk_key(chunk_x, chunk_z)
        
        if key not in self.loaded_chunks:
            return
        
        chunk_data = self.loaded_chunks[key]
        
        # Destroy terrain
        if chunk_data['terrain']:
            destroy(chunk_data['terrain'])
        
        # Destroy trees
        for tree in chunk_data['trees']:
            destroy(tree)
        
        # Destroy rocks
        for rock in chunk_data['rocks']:
            destroy(rock)
        
        # Remove from loaded chunks
        del self.loaded_chunks[key]
    
    def unload_distant_chunks(self, player_chunk_x: int, player_chunk_z: int, unload_distance: int):
        """Unload chunks that are too far from the player."""
        chunks_to_unload = []
        
        for key in self.loaded_chunks.keys():
            chunk_x, chunk_z = map(int, key.split('_'))
            
            # Calculate distance from player
            distance_x = abs(chunk_x - player_chunk_x)
            distance_z = abs(chunk_z - player_chunk_z)
            
            # Unload if too far
            if distance_x > unload_distance or distance_z > unload_distance:
                chunks_to_unload.append((chunk_x, chunk_z))
        
        # Unload distant chunks
        for chunk_x, chunk_z in chunks_to_unload:
            self.unload_chunk(chunk_x, chunk_z)
    
    def get_loaded_chunk_count(self) -> int:
        """Get the number of currently loaded chunks."""
        return len(self.loaded_chunks)
    
    def get_chunk_at_position(self, x: float, z: float) -> tuple:
        """Get the chunk coordinates for a world position."""
        chunk_x = int(x // self.chunk_size)
        chunk_z = int(z // self.chunk_size)
        return (chunk_x, chunk_z)
    
    def unload_all_chunks(self):
        """Unload all chunks."""
        chunks_to_unload = list(self.loaded_chunks.keys())
        for key in chunks_to_unload:
            chunk_x, chunk_z = map(int, key.split('_'))
            self.unload_chunk(chunk_x, chunk_z)
