"""
Procedural Terrain System
Generates infinite terrain using Perlin noise for the jungle environment.
"""

from ursina import *
from noise import pnoise2
import random
import math


class ProceduralTerrain:
    """
    Manages procedural terrain generation using Perlin noise.
    Creates varied terrain with hills, valleys, and uneven ground.
    """
    
    def __init__(self):
        # Noise parameters
        self.scale = 0.02
        self.octaves = 4
        self.persistence = 0.5
        self.lacunarity = 2.0
        self.seed = random.randint(0, 10000)
        
        # Terrain parameters
        self.base_height = 0
        self.height_multiplier = 8
        self.water_level = -2
        
        # Chunk cache
        self.chunks = {}
        self.chunk_size = 50
        self.vertices_per_chunk = 32
        
    def get_height_at(self, x: float, z: float) -> float:
        """
        Get terrain height at a specific world position.
        Uses multiple octaves of Perlin noise for natural-looking terrain.
        """
        # Base terrain
        height = pnoise2(
            x * self.scale, 
            z * self.scale,
            octaves=self.octaves,
            persistence=self.persistence,
            lacunarity=self.lacunarity,
            repeatx=1024,
            repeaty=1024,
            base=self.seed
        )
        
        # Add detail noise
        detail = pnoise2(
            x * self.scale * 4,
            z * self.scale * 4,
            octaves=2,
            persistence=0.3,
            lacunarity=2.0,
            repeatx=1024,
            repeaty=1024,
            base=self.seed + 1000
        )
        
        # Combine and scale
        total_height = (height + detail * 0.3) * self.height_multiplier
        
        return self.base_height + total_height
    
    def generate_chunk_mesh(self, chunk_x: int, chunk_z: int) -> Entity:
        """
        Generate a terrain chunk mesh for the given chunk coordinates.
        """
        # Calculate world position of chunk
        world_x = chunk_x * self.chunk_size
        world_z = chunk_z * self.chunk_size
        
        # Generate vertices
        vertices = []
        uvs = []
        normals = []
        
        resolution = self.vertices_per_chunk
        step = self.chunk_size / resolution
        
        for i in range(resolution + 1):
            for j in range(resolution + 1):
                x = world_x + j * step
                z = world_z + i * step
                y = self.get_height_at(x, z)
                
                vertices.append(Vec3(x, y, z))
                uvs.append(Vec2(j / resolution, i / resolution))
        
        # Generate triangles
        triangles = []
        for i in range(resolution):
            for j in range(resolution):
                # Calculate vertex indices
                idx = i * (resolution + 1) + j
                
                # First triangle
                triangles.append(idx)
                triangles.append(idx + resolution + 1)
                triangles.append(idx + 1)
                
                # Second triangle
                triangles.append(idx + 1)
                triangles.append(idx + resolution + 1)
                triangles.append(idx + resolution + 2)
        
        # Create mesh
        mesh = Mesh(
            vertices=vertices,
            triangles=triangles,
            uvs=uvs,
            normals=normals,
            static=True
        )
        
        # Create entity
        terrain_entity = Entity(
            model=mesh,
            color=color.rgb(40, 35, 30),
            collider='mesh',
            shader=None
        )
        
        return terrain_entity
    
    def get_chunk_key(self, chunk_x: int, chunk_z: int) -> str:
        """Get a unique key for a chunk."""
        return f"{chunk_x}_{chunk_z}"
    
    def is_chunk_loaded(self, chunk_x: int, chunk_z: int) -> bool:
        """Check if a chunk is already loaded."""
        return self.get_chunk_key(chunk_x, chunk_z) in self.chunks
    
    def load_chunk(self, chunk_x: int, chunk_z: int) -> Entity:
        """Load a terrain chunk."""
        key = self.get_chunk_key(chunk_x, chunk_z)
        
        if key in self.chunks:
            return self.chunks[key]
        
        chunk_entity = self.generate_chunk_mesh(chunk_x, chunk_z)
        self.chunks[key] = chunk_entity
        
        return chunk_entity
    
    def unload_chunk(self, chunk_x: int, chunk_z: int):
        """Unload a terrain chunk."""
        key = self.get_chunk_key(chunk_x, chunk_z)
        
        if key in self.chunks:
            destroy(self.chunks[key])
            del self.chunks[key]
    
    def unload_all_chunks(self):
        """Unload all terrain chunks."""
        for key in list(self.chunks.keys()):
            destroy(self.chunks[key])
            del self.chunks[key]
