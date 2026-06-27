"""
Fog System
Implements Silent Hill-style dense fog with breathing effects and color variations.
"""

from ursina import *
import random
import math


class FogSystem:
    """
    Manages atmospheric fog effects for the horror atmosphere.
    Creates dense, breathing fog with subtle color variations.
    """
    
    def __init__(self):
        # Fog parameters
        self.base_density = 0.015
        self.density_variation = 0.005
        self.phase = 0
        self.breathing_speed = 0.5
        
        # Fog color parameters
        self.base_color = color.rgb(180, 180, 190)
        self.color_variation = 5
        self.color_phase = 0
        
        # Fog layers for depth
        self.fog_layers = []
        self.layer_count = 3
        
        # Initialize fog
        self.initialize_fog()
        
    def initialize_fog(self):
        """Initialize the fog system."""
        scene.fog_density = self.base_density
        scene.fog_color = self.base_color
        
        # Create fog volume entities for depth effect
        for i in range(self.layer_count):
            layer = Entity(
                model='cube',
                color=color.rgba(180, 180, 190, 20 - i * 5),
                scale=100 + i * 50,
                position=(0, 0, 0),
                double_sided=True,
                shader=None
            )
            self.fog_layers.append(layer)
    
    def update(self, dt: float):
        """Update fog animation each frame."""
        # Update breathing phase
        self.phase += dt * self.breathing_speed
        self.color_phase += dt * 0.7
        
        # Calculate current fog density
        density = self.base_density + math.sin(self.phase) * self.density_variation
        scene.fog_density = max(0.005, min(0.03, density))
        
        # Calculate current fog color
        color_variation = math.sin(self.color_phase) * self.color_variation
        current_color = color.rgb(
            self.base_color.r + color_variation,
            self.base_color.g + color_variation,
            self.base_color.b + color_variation
        )
        scene.fog_color = current_color
        
        # Update fog layers
        self.update_fog_layers(current_color)
    
    def update_fog_layers(self, fog_color: color.Color):
        """Update the visual fog layers."""
        for i, layer in enumerate(self.fog_layers):
            # Subtle color variation per layer
            layer_color = color.rgb(
                fog_color.r + random.uniform(-2, 2),
                fog_color.g + random.uniform(-2, 2),
                fog_color.b + random.uniform(-2, 2)
            )
            layer.color = color.rgba(
                layer_color.r,
                layer_color.g,
                layer_color.b,
                15 - i * 4
            )
            
            # Subtle scale pulsing
            pulsing = math.sin(self.phase + i) * 2
            layer.scale = (100 + i * 50 + pulsing, 100 + i * 50 + pulsing, 100 + i * 50 + pulsing)
    
    def set_density(self, density: float):
        """Set the fog density directly."""
        self.base_density = max(0.005, min(0.03, density))
        scene.fog_density = self.base_density
    
    def set_color(self, fog_color: color.Color):
        """Set the fog color directly."""
        self.base_color = fog_color
        scene.fog_color = fog_color
    
    def increase_density(self, amount: float):
        """Increase fog density."""
        self.base_density = min(0.03, self.base_density + amount)
    
    def decrease_density(self, amount: float):
        """Decrease fog density."""
        self.base_density = max(0.005, self.base_density - amount)
    
    def trigger_fog_surge(self, intensity: float = 1.5):
        """Trigger a temporary fog surge for horror effect."""
        self.base_density = min(0.03, self.base_density * intensity)
        invoke(self.restore_fog, delay=2)
    
    def restore_fog(self):
        """Restore fog to base density."""
        self.base_density = 0.015
    
    def get_current_density(self) -> float:
        """Get the current fog density."""
        return scene.fog_density
    
    def get_current_color(self) -> color.Color:
        """Get the current fog color."""
        return scene.fog_color
