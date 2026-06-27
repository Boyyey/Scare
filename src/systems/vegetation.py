"""
Vegetation System
Adds procedural vegetation details like leaves, ferns, and ground cover.
"""

from ursina import *
import random
import math


class VegetationSystem:
    """
    Manages procedural vegetation for the jungle environment.
    Creates dead leaves, ferns, and ground cover for atmosphere.
    """
    
    def __init__(self):
        self.vegetation_types = ['dead_leaves', 'ferns', 'ground_cover', 'hanging_vines']
        self.vegetation_entities = []
        self.max_vegetation_count = 500
        
    def generate_vegetation_patch(self, center: Vec3, radius: float, density: float = 0.05) -> list:
        """Generate a patch of vegetation around a center point."""
        vegetation = []
        area = math.pi * radius * radius
        vegetation_count = int(area * density)
        
        for _ in range(vegetation_count):
            angle = random.uniform(0, 360)
            distance = random.uniform(0, radius)
            
            x = center.x + math.cos(math.radians(angle)) * distance
            z = center.z + math.sin(math.radians(angle)) * distance
            
            position = Vec3(x, center.y, z)
            veg_type = random.choice(self.vegetation_types)
            
            entity = self.create_vegetation(position, veg_type)
            if entity:
                vegetation.append(entity)
                self.vegetation_entities.append(entity)
        
        # Limit total vegetation count
        while len(self.vegetation_entities) > self.max_vegetation_count:
            oldest = self.vegetation_entities.pop(0)
            destroy(oldest)
        
        return vegetation
    
    def create_vegetation(self, position: Vec3, veg_type: str) -> Entity:
        """Create a single vegetation entity."""
        if veg_type == 'dead_leaves':
            return self.create_dead_leaves(position)
        elif veg_type == 'ferns':
            return self.create_fern(position)
        elif veg_type == 'ground_cover':
            return self.create_ground_cover(position)
        elif veg_type == 'hanging_vines':
            return self.create_hanging_vine(position)
        return None
    
    def create_dead_leaves(self, position: Vec3) -> Entity:
        """Create scattered dead leaves on the ground."""
        leaf = Entity(
            model='plane',
            color=color.rgb(60, 45, 30),
            scale=random.uniform(0.3, 0.6),
            position=position,
            rotation=(90, random.uniform(0, 360), random.uniform(-30, 30)),
            collider=None
        )
        return leaf
    
    def create_fern(self, position: Vec3) -> Entity:
        """Create a dead fern plant."""
        fern = Entity(position=position)
        
        # Stem
        stem_height = random.uniform(0.3, 0.6)
        stem = Entity(
            parent=fern,
            model='cube',
            color=color.rgb(50, 40, 30),
            scale=(0.05, stem_height, 0.05),
            position=(0, stem_height / 2, 0),
            collider=None
        )
        
        # Fronds (dead, brown)
        frond_count = random.randint(3, 5)
        for i in range(frond_count):
            angle = (i / frond_count) * 360
            frond_length = random.uniform(0.2, 0.4)
            
            frond = Entity(
                parent=fern,
                model='cube',
                color=color.rgb(55, 45, 35),
                scale=(0.03, frond_length, 0.1),
                position=(0, stem_height * 0.8, 0),
                rotation=(random.uniform(-30, -10), angle, random.uniform(-20, 20)),
                collider=None
            )
        
        return fern
    
    def create_ground_cover(self, position: Vec3) -> Entity:
        """Create ground cover vegetation."""
        cover = Entity(
            model='cube',
            color=color.rgb(45, 55, 35),
            scale=random.uniform(0.2, 0.4),
            position=position,
            rotation=(random.uniform(-10, 10), random.uniform(0, 360), random.uniform(-10, 10)),
            collider=None
        )
        return cover
    
    def create_hanging_vine(self, position: Vec3) -> Entity:
        """Create a hanging vine (requires attachment point above)."""
        vine_length = random.uniform(1, 3)
        
        vine = Entity(
            model='cube',
            color=color.rgb(40, 50, 30),
            scale=(0.05, vine_length, 0.05),
            position=position,
            collider=None
        )
        
        return vine
    
    def update(self, player_position: Vec3):
        """Update vegetation system - remove distant vegetation."""
        removal_distance = 50
        
        # Remove vegetation that's too far from player
        remaining_vegetation = []
        for veg in self.vegetation_entities:
            distance = distance_xz(veg.position, player_position)
            if distance < removal_distance:
                remaining_vegetation.append(veg)
            else:
                destroy(veg)
        
        self.vegetation_entities = remaining_vegetation
    
    def clear_all(self):
        """Clear all vegetation."""
        for veg in self.vegetation_entities:
            destroy(veg)
        self.vegetation_entities.clear()
