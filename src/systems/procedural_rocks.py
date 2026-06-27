"""
Procedural Rock Generator
Creates various types of rocks and stones for the jungle environment.
"""

from ursina import *
import random
import math


class ProceduralRockGenerator:
    """
    Generates procedural rocks using combined geometric shapes.
    Creates mossy, ancient-looking stones suitable for a horror atmosphere.
    """
    
    def __init__(self):
        self.rock_types = ['boulder', 'standing_stone', 'rock_pile', 'mossy_stone']
        self.min_scale = 0.5
        self.max_scale = 2.0
        
    def generate_rock(self, position: Vec3, rock_type: str = None) -> Entity:
        """
        Generate a rock at the specified position.
        """
        if rock_type is None:
            rock_type = random.choice(self.rock_types)
        
        scale = random.uniform(self.min_scale, self.max_scale)
        
        if rock_type == 'boulder':
            return self.create_boulder(position, scale)
        elif rock_type == 'standing_stone':
            return self.create_standing_stone(position, scale)
        elif rock_type == 'rock_pile':
            return self.create_rock_pile(position, scale)
        elif rock_type == 'mossy_stone':
            return self.create_mossy_stone(position, scale)
        else:
            return self.create_boulder(position, scale)
    
    def create_boulder(self, position: Vec3, scale: float) -> Entity:
        """Create a large boulder."""
        rock = Entity(position=position)
        
        # Main boulder shape
        base_size = random.uniform(2, 4) * scale
        height = base_size * random.uniform(0.6, 0.9)
        
        boulder = Entity(
            parent=rock,
            model='cube',
            color=color.rgb(70, 65, 60),
            scale=(base_size, height, base_size * 0.8),
            position=(0, height / 2, 0),
            collider='box'
        )
        
        # Add surface detail - smaller rocks
        detail_count = random.randint(2, 4)
        for _ in range(detail_count):
            detail_size = base_size * random.uniform(0.2, 0.4)
            detail = Entity(
                parent=rock,
                model='cube',
                color=color.rgb(65, 60, 55),
                scale=detail_size,
                position=(
                    random.uniform(-base_size * 0.4, base_size * 0.4),
                    height * random.uniform(0.3, 0.8),
                    random.uniform(-base_size * 0.4, base_size * 0.4)
                ),
                collider=None
            )
        
        # Moss patches
        if random.random() > 0.5:
            moss_count = random.randint(1, 3)
            for _ in range(moss_count):
                moss = Entity(
                    parent=rock,
                    model='cube',
                    color=color.rgb(45, 55, 40),
                    scale=random.uniform(0.3, 0.6) * scale,
                    position=(
                        random.uniform(-base_size * 0.3, base_size * 0.3),
                        height * random.uniform(0.5, 0.9),
                        random.uniform(-base_size * 0.3, base_size * 0.3)
                    ),
                    collider=None
                )
        
        return rock
    
    def create_standing_stone(self, position: Vec3, scale: float) -> Entity:
        """Create a mysterious standing stone."""
        rock = Entity(position=position)
        
        # Stone pillar
        width = random.uniform(1, 2) * scale
        height = random.uniform(4, 7) * scale
        depth = random.uniform(0.8, 1.5) * scale
        
        stone = Entity(
            parent=rock,
            model='cube',
            color=color.rgb(75, 70, 65),
            scale=(width, height, depth),
            position=(0, height / 2, 0),
            rotation=(0, random.uniform(0, 360), random.uniform(-5, 5)),
            collider='box'
        )
        
        # Weathering marks
        for _ in range(random.randint(3, 6)):
            mark = Entity(
                parent=stone,
                model='cube',
                color=color.rgb(60, 55, 50),
                scale=(random.uniform(0.1, 0.3), random.uniform(0.2, 0.5), random.uniform(0.1, 0.3)),
                position=(
                    random.uniform(-0.4, 0.4),
                    random.uniform(-0.4, 0.4),
                    random.uniform(-0.5, 0.5)
                ),
                collider=None
            )
        
        # Lichen/moss at top
        if random.random() > 0.3:
            top_moss = Entity(
                parent=rock,
                model='cube',
                color=color.rgb(50, 60, 45),
                scale=(width * 0.8, 0.3, depth * 0.8),
                position=(0, height - 0.15, 0),
                collider=None
            )
        
        return rock
    
    def create_rock_pile(self, position: Vec3, scale: float) -> Entity:
        """Create a pile of smaller rocks."""
        rock = Entity(position=position)
        
        rock_count = random.randint(4, 8)
        
        for i in range(rock_count):
            rock_size = random.uniform(0.5, 1.5) * scale
            rock_height = rock_size * random.uniform(0.5, 0.8)
            
            individual_rock = Entity(
                parent=rock,
                model='cube',
                color=color.rgb(68, 63, 58),
                scale=(rock_size, rock_height, rock_size * 0.9),
                position=(
                    random.uniform(-1.5, 1.5) * scale,
                    rock_height / 2 + random.uniform(0, 0.5) * scale,
                    random.uniform(-1.5, 1.5) * scale
                ),
                rotation=(random.uniform(-20, 20), random.uniform(0, 360), random.uniform(-20, 20)),
                collider='box' if i == 0 else None
            )
        
        return rock
    
    def create_mossy_stone(self, position: Vec3, scale: float) -> Entity:
        """Create a stone covered in thick moss."""
        rock = Entity(position=position)
        
        # Base stone
        base_size = random.uniform(1.5, 3) * scale
        height = base_size * random.uniform(0.4, 0.7)
        
        stone = Entity(
            parent=rock,
            model='cube',
            color=color.rgb(65, 60, 55),
            scale=(base_size, height, base_size * 0.9),
            position=(0, height / 2, 0),
            collider='box'
        )
        
        # Thick moss coverage
        moss_coverage = random.uniform(0.4, 0.8)
        moss_patches = int(moss_coverage * 20)
        
        for _ in range(moss_patches):
            moss_size = random.uniform(0.2, 0.5) * scale
            moss = Entity(
                parent=rock,
                model='cube',
                color=color.rgb(40, 55, 35),
                scale=moss_size,
                position=(
                    random.uniform(-base_size * 0.4, base_size * 0.4),
                    height + random.uniform(0, moss_size * 0.5),
                    random.uniform(-base_size * 0.4, base_size * 0.4)
                ),
                collider=None
            )
        
        return rock
    
    def generate_scattered_rocks(self, center: Vec3, radius: float, density: float = 0.01) -> list:
        """Generate scattered rocks around a center point."""
        rocks = []
        area = math.pi * radius * radius
        rock_count = int(area * density)
        
        for _ in range(rock_count):
            angle = random.uniform(0, 360)
            distance = random.uniform(0, radius)
            
            x = center.x + math.cos(math.radians(angle)) * distance
            z = center.z + math.sin(math.radians(angle)) * distance
            
            position = Vec3(x, center.y, z)
            rock = self.generate_rock(position)
            rocks.append(rock)
        
        return rocks
