"""
Procedural Tree Generator
Creates various types of trees for the jungle environment.
"""

from ursina import *
import random
import math


class ProceduralTreeGenerator:
    """
    Generates procedural trees using combined geometric shapes.
    Creates twisted, dead-looking trees suitable for a horror atmosphere.
    """
    
    def __init__(self):
        self.tree_types = ['dead_oak', 'twisted_pine', 'ancient_willow', 'scorched_birch']
        self.min_scale = 0.8
        self.max_scale = 1.5
        
    def generate_tree(self, position: Vec3, tree_type: str = None) -> Entity:
        """
        Generate a tree at the specified position.
        """
        if tree_type is None:
            tree_type = random.choice(self.tree_types)
        
        scale = random.uniform(self.min_scale, self.max_scale)
        
        if tree_type == 'dead_oak':
            return self.create_dead_oak(position, scale)
        elif tree_type == 'twisted_pine':
            return self.create_twisted_pine(position, scale)
        elif tree_type == 'ancient_willow':
            return self.create_ancient_willow(position, scale)
        elif tree_type == 'scorched_birch':
            return self.create_scorched_birch(position, scale)
        else:
            return self.create_dead_oak(position, scale)
    
    def create_dead_oak(self, position: Vec3, scale: float) -> Entity:
        """Create a dead oak tree with twisted branches."""
        tree = Entity(position=position)
        
        # Trunk - twisted and gnarled
        trunk_height = 8 * scale
        trunk_radius = 0.8 * scale
        
        trunk = Entity(
            parent=tree,
            model='cube',
            color=color.rgb(60, 50, 40),
            scale=(trunk_radius * 2, trunk_height, trunk_radius * 2),
            position=(0, trunk_height / 2, 0),
            collider='box'
        )
        
        # Main branches
        branch_count = random.randint(4, 7)
        for i in range(branch_count):
            angle = (i / branch_count) * 360
            branch_length = random.uniform(3, 6) * scale
            branch_radius = random.uniform(0.2, 0.4) * scale
            
            branch = Entity(
                parent=tree,
                model='cube',
                color=color.rgb(55, 45, 35),
                scale=(branch_radius * 2, branch_length, branch_radius * 2),
                position=(0, trunk_height * 0.7, 0),
                rotation=(random.uniform(-30, -10), angle, random.uniform(-20, 20)),
                collider=None
            )
            
            # Sub-branches
            if random.random() > 0.5:
                sub_branch_length = branch_length * 0.6
                sub_branch = Entity(
                    parent=branch,
                    model='cube',
                    color=color.rgb(50, 40, 30),
                    scale=(branch_radius, sub_branch_length, branch_radius),
                    position=(0, branch_length / 2, 0),
                    rotation=(random.uniform(-45, -20), random.uniform(-30, 30), 0),
                    collider=None
                )
        
        # Dead leaves (sparse, brown)
        if random.random() > 0.7:
            leaf_count = random.randint(3, 8)
            for _ in range(leaf_count):
                leaf = Entity(
                    parent=tree,
                    model='cube',
                    color=color.rgb(80, 60, 40),
                    scale=random.uniform(0.5, 1.0),
                    position=(
                        random.uniform(-2, 2) * scale,
                        trunk_height + random.uniform(1, 3) * scale,
                        random.uniform(-2, 2) * scale
                    ),
                    rotation=(random.uniform(0, 360), random.uniform(0, 360), random.uniform(0, 360)),
                    collider=None
                )
        
        return tree
    
    def create_twisted_pine(self, position: Vec3, scale: float) -> Entity:
        """Create a twisted pine tree."""
        tree = Entity(position=position)
        
        # Trunk - tall and thin
        trunk_height = 12 * scale
        trunk_radius = 0.5 * scale
        
        trunk = Entity(
            parent=tree,
            model='cube',
            color=color.rgb(70, 60, 50),
            scale=(trunk_radius * 2, trunk_height, trunk_radius * 2),
            position=(0, trunk_height / 2, 0),
            collider='box'
        )
        
        # Foliage layers (dead, sparse)
        layer_count = random.randint(3, 5)
        for i in range(layer_count):
            layer_y = trunk_height * (0.3 + i * 0.2)
            layer_radius = (2.5 - i * 0.3) * scale
            
            layer = Entity(
                parent=tree,
                model='sphere',
                color=color.rgb(40, 35, 30),
                scale=(layer_radius * 2, layer_radius, layer_radius * 2),
                position=(0, layer_y, 0),
                collider=None
            )
        
        # Twisted top
        top_branch = Entity(
            parent=tree,
            model='cube',
            color=color.rgb(65, 55, 45),
            scale=(0.2 * scale, 2 * scale, 0.2 * scale),
            position=(0, trunk_height, 0),
            rotation=(random.uniform(-20, 20), random.uniform(0, 360), random.uniform(-20, 20)),
            collider=None
        )
        
        return tree
    
    def create_ancient_willow(self, position: Vec3, scale: float) -> Entity:
        """Create an ancient willow with hanging dead branches."""
        tree = Entity(position=position)
        
        # Trunk - thick and ancient
        trunk_height = 6 * scale
        trunk_radius = 1.2 * scale
        
        trunk = Entity(
            parent=tree,
            model='cube',
            color=color.rgb(55, 45, 35),
            scale=(trunk_radius * 2, trunk_height, trunk_radius * 2),
            position=(0, trunk_height / 2, 0),
            collider='box'
        )
        
        # Main canopy structure
        canopy_radius = 4 * scale
        canopy = Entity(
            parent=tree,
            model='sphere',
            color=color.rgb(50, 40, 30),
            scale=(canopy_radius * 2, canopy_radius * 1.5, canopy_radius * 2),
            position=(0, trunk_height + canopy_radius * 0.5, 0),
            collider=None
        )
        
        # Hanging branches
        hanging_count = random.randint(8, 15)
        for i in range(hanging_count):
            angle = (i / hanging_count) * 360
            branch_length = random.uniform(3, 6) * scale
            
            hanging_branch = Entity(
                parent=tree,
                model='cube',
                color=color.rgb(45, 35, 25),
                scale=(0.15 * scale, branch_length, 0.15 * scale),
                position=(
                    math.cos(math.radians(angle)) * canopy_radius * 0.8,
                    trunk_height + canopy_radius * 0.8,
                    math.sin(math.radians(angle)) * canopy_radius * 0.8
                ),
                rotation=(90, angle, 0),
                collider=None
            )
        
        return tree
    
    def create_scorched_birch(self, position: Vec3, scale: float) -> Entity:
        """Create a scorched birch tree."""
        tree = Entity(position=position)
        
        # Trunk - birch with dark markings
        trunk_height = 10 * scale
        trunk_radius = 0.4 * scale
        
        trunk = Entity(
            parent=tree,
            model='cube',
            color=color.rgb(50, 45, 40),
            scale=(trunk_radius * 2, trunk_height, trunk_radius * 2),
            position=(0, trunk_height / 2, 0),
            collider='box'
        )
        
        # Dark scorch marks
        for _ in range(random.randint(3, 6)):
            mark = Entity(
                parent=trunk,
                model='cube',
                color=color.rgb(20, 15, 10),
                scale=(0.3, random.uniform(0.5, 1.5), 0.3),
                position=(
                    random.uniform(-0.8, 0.8),
                    random.uniform(-0.4, 0.4),
                    random.uniform(-0.8, 0.8)
                ),
                collider=None
            )
        
        # Branches - sparse and broken
        branch_count = random.randint(3, 5)
        for i in range(branch_count):
            angle = (i / branch_count) * 360 + random.uniform(-20, 20)
            branch_length = random.uniform(2, 4) * scale
            
            branch = Entity(
                parent=tree,
                model='cube',
                color=color.rgb(45, 40, 35),
                scale=(0.15 * scale, branch_length, 0.15 * scale),
                position=(0, trunk_height * 0.8, 0),
                rotation=(random.uniform(-40, -20), angle, random.uniform(-15, 15)),
                collider=None
            )
        
        return tree
    
    def generate_forest_patch(self, center: Vec3, radius: float, density: float = 0.02) -> list:
        """Generate a patch of trees around a center point."""
        trees = []
        area = math.pi * radius * radius
        tree_count = int(area * density)
        
        for _ in range(tree_count):
            # Random position within radius
            angle = random.uniform(0, 360)
            distance = random.uniform(0, radius)
            
            x = center.x + math.cos(math.radians(angle)) * distance
            z = center.z + math.sin(math.radians(angle)) * distance
            
            position = Vec3(x, center.y, z)
            tree = self.generate_tree(position)
            trees.append(tree)
        
        return trees
