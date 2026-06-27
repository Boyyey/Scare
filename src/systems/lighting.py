"""
Lighting System
Handles atmospheric lighting for the horror environment.
"""

from ursina import *
import random
import math


class LightingSystem:
    """
    Manages atmospheric lighting for the horror jungle.
    Creates dim, eerie lighting suitable for Silent Hill-style atmosphere.
    """
    
    def __init__(self):
        # Light sources
        self.ambient_light = None
        self.directional_light = None
        self.point_lights = []
        
        # Lighting parameters
        self.ambient_intensity = 0.3
        self.directional_intensity = 0.4
        self.light_color = color.rgb(100, 100, 110)
        
        # Flicker parameters
        self.flicker_phase = 0
        self.flicker_speed = 2.0
        self.flicker_intensity = 0.1
        
        # Initialize lighting
        self.initialize_lighting()
        
    def initialize_lighting(self):
        """Initialize all light sources."""
        # Ambient light - dim and grey
        self.ambient_light = AmbientLight(
            color=color.rgb(
                self.light_color.r * self.ambient_intensity,
                self.light_color.g * self.ambient_intensity,
                self.light_color.b * self.ambient_intensity
            )
        )
        
        # Directional light - simulating overcast sky
        direction = Vec3(0.5, -1, 0.3).normalized()
        self.directional_light = DirectionalLight(
            color=color.rgb(
                self.light_color.r * self.directional_intensity,
                self.light_color.g * self.directional_intensity,
                self.light_color.b * self.directional_intensity
            ),
            direction=direction,
            shadows=False
        )
        
        # Scattered point lights for atmosphere
        for _ in range(8):
            pos = (
                random.uniform(-100, 100),
                random.uniform(3, 15),
                random.uniform(-100, 100)
            )
            point_light = PointLight(
                color=color.rgb(80, 80, 90),
                position=pos,
                range=25
            )
            self.point_lights.append(point_light)
    
    def update(self, dt: float):
        """Update lighting effects each frame."""
        # Update flicker phase
        self.flicker_phase += dt * self.flicker_speed
        
        # Apply subtle flicker to ambient light
        flicker = math.sin(self.flicker_phase) * self.flicker_intensity
        current_ambient = self.ambient_intensity + flicker * 0.1
        
        if self.ambient_light:
            self.ambient_light.color = color.rgb(
                self.light_color.r * current_ambient,
                self.light_color.g * current_ambient,
                self.light_color.b * current_ambient
            )
        
        # Subtle color variation
        color_variation = math.sin(self.flicker_phase * 0.5) * 5
        current_color = color.rgb(
            self.light_color.r + color_variation,
            self.light_color.g + color_variation,
            self.light_color.b + color_variation
        )
        
        if self.directional_light:
            self.directional_light.color = color.rgb(
                current_color.r * self.directional_intensity,
                current_color.g * self.directional_intensity,
                current_color.b * self.directional_intensity
            )
    
    def set_ambient_intensity(self, intensity: float):
        """Set the ambient light intensity."""
        self.ambient_intensity = max(0.1, min(0.8, intensity))
    
    def set_directional_intensity(self, intensity: float):
        """Set the directional light intensity."""
        self.directional_intensity = max(0.1, min(0.8, intensity))
    
    def set_light_color(self, light_color: color.Color):
        """Set the base light color."""
        self.light_color = light_color
    
    def trigger_light_flicker(self, intensity: float = 0.3, duration: float = 0.5):
        """Trigger a temporary light flicker effect."""
        original_intensity = self.ambient_intensity
        self.ambient_intensity = max(0.1, original_intensity - intensity)
        invoke(lambda: setattr(self, 'ambient_intensity', original_intensity), delay=duration)
    
    def increase_darkness(self, amount: float):
        """Increase the darkness of the scene."""
        self.ambient_intensity = max(0.1, self.ambient_intensity - amount)
        self.directional_intensity = max(0.1, self.directional_intensity - amount)
    
    def decrease_darkness(self, amount: float):
        """Decrease the darkness of the scene."""
        self.ambient_intensity = min(0.8, self.ambient_intensity + amount)
        self.directional_intensity = min(0.8, self.directional_intensity + amount)
