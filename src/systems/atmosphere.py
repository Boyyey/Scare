"""
Atmosphere System
Implements audio and visual atmosphere for dread.
Creates an oppressive, unsettling atmosphere that enhances the psychological horror.
"""

import pygame
import random
import math
from typing import Dict, Tuple, List, Optional
from dataclasses import dataclass
from enum import Enum

from src.types import CognitivePhase


class AtmosphereLayer(Enum):
    """Layers of atmosphere that can be applied."""
    VISUAL_NOISE = 0
    COLOR_SHIFT = 1
    VIGNETTE = 2
    GRAIN = 3
    DISTORTION = 4
    FLICKER = 5


@dataclass
class AtmosphereParameter:
    """A parameter that controls atmosphere intensity."""
    name: str
    value: float
    target_value: float
    transition_rate: float
    min_value: float
    max_value: float
    
    def update(self, dt: float):
        """Update the parameter toward its target value."""
        if self.value < self.target_value:
            self.value = min(self.target_value, 
                self.value + self.transition_rate * dt)
        elif self.value > self.target_value:
            self.value = max(self.target_value, 
                self.value - self.transition_rate * dt)
        
        self.value = max(self.min_value, min(self.max_value, self.value))


class AtmosphereSystem:
    """
    Manages the audio and visual atmosphere of the game.
    Creates dread through subtle, oppressive environmental effects.
    """
    
    def __init__(self):
        # Initialize atmosphere parameters
        self.parameters = {
            'noise_intensity': AtmosphereParameter('noise_intensity', 0.0, 0.0, 0.5, 0.0, 1.0),
            'vignette_strength': AtmosphereParameter('vignette_strength', 0.0, 0.0, 0.3, 0.0, 1.0),
            'grain_density': AtmosphereParameter('grain_density', 0.0, 0.0, 0.4, 0.0, 1.0),
            'distortion_level': AtmosphereParameter('distortion_level', 0.0, 0.0, 0.2, 0.0, 1.0),
            'flicker_intensity': AtmosphereParameter('flicker_intensity', 0.0, 0.0, 0.6, 0.0, 1.0),
            'color_shift_amount': AtmosphereParameter('color_shift_amount', 0.0, 0.0, 0.3, 0.0, 1.0),
            'breathing_rate': AtmosphereParameter('breathing_rate', 0.5, 0.5, 0.1, 0.1, 2.0)
        }
        
        # Current cognitive phase
        self.current_phase = CognitivePhase.COHERENCE
        
        # Time tracking
        self.time_elapsed = 0.0
        self.breathing_phase = 0.0
        
        # Pre-generated noise surface
        self.noise_surface = None
        self.noise_size = 256
        
        # Flicker tracking
        self.last_flicker_time = 0.0
        self.flicker_duration = 0.0
        self.is_flickering = False
        
        # Color shift tracking
        self.color_shift_phase = 0.0
        
    def update(self, phase: CognitivePhase, entropy_level: float, drift_intensity: float):
        """Update atmosphere based on game state."""
        self.current_phase = phase
        self.time_elapsed += 0.016  # Approximate for 60 FPS
        self.breathing_phase += self.parameters['breathing_rate'].value * 0.016
        
        # Update target values based on phase and entropy
        self._update_target_values(phase, entropy_level, drift_intensity)
        
        # Update all parameters
        for param in self.parameters.values():
            param.update(0.016)
        
        # Update flicker
        self._update_flicker(entropy_level)
        
        # Update color shift
        self._update_color_shift(entropy_level)
        
        # Regenerate noise surface if needed
        if self.noise_surface is None:
            self._generate_noise_surface()
    
    def _update_target_values(self, phase: CognitivePhase, entropy_level: float, 
                             drift_intensity: float):
        """Update target values for atmosphere parameters."""
        # Base targets on entropy level
        base_intensity = entropy_level
        
        # Phase-specific adjustments
        phase_multipliers = {
            CognitivePhase.COHERENCE: 0.0,
            CognitivePhase.DOUBT: 0.3,
            CognitivePhase.COGNITIVE_STRAIN: 0.6,
            CognitivePhase.DISSOLUTION: 0.9
        }
        
        multiplier = phase_multipliers.get(phase, 0.0)
        
        # Set target values
        self.parameters['noise_intensity'].target_value = base_intensity * multiplier * 0.7
        self.parameters['vignette_strength'].target_value = base_intensity * multiplier * 0.5
        self.parameters['grain_density'].target_value = base_intensity * multiplier * 0.6
        self.parameters['distortion_level'].target_value = drift_intensity * multiplier * 0.4
        self.parameters['flicker_intensity'].target_value = base_intensity * multiplier * 0.8
        self.parameters['color_shift_amount'].target_value = base_intensity * multiplier * 0.3
        
        # Breathing rate increases with entropy
        self.parameters['breathing_rate'].target_value = 0.5 + base_intensity * 1.5
    
    def _update_flicker(self, entropy_level: float):
        """Update screen flicker effect."""
        current_time = pygame.time.get_ticks() / 1000.0
        
        if not self.is_flickering:
            # Chance to start flickering
            if random.random() < self.parameters['flicker_intensity'].value * 0.02:
                self.is_flickering = True
                self.last_flicker_time = current_time
                self.flicker_duration = random.uniform(0.05, 0.2)
        else:
            # Check if flicker should end
            if current_time - self.last_flicker_time > self.flicker_duration:
                self.is_flickering = False
    
    def _update_color_shift(self, entropy_level: float):
        """Update color shift phase."""
        shift_speed = 0.5 + entropy_level * 2.0
        self.color_shift_phase += shift_speed * 0.016
    
    def _generate_noise_surface(self):
        """Generate a noise surface for visual effects."""
        self.noise_surface = pygame.Surface((self.noise_size, self.noise_size))
        
        for x in range(self.noise_size):
            for y in range(self.noise_size):
                noise_value = random.randint(0, 255)
                self.noise_surface.set_at((x, y), (noise_value, noise_value, noise_value))
    
    def render(self, surface: pygame.Surface, width: int, height: int, entropy_level: float):
        """Render all atmosphere effects."""
        # Create atmosphere overlay surface
        atmosphere_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        # Apply visual noise
        self._render_noise(atmosphere_surface, width, height)
        
        # Apply vignette
        self._render_vignette(atmosphere_surface, width, height)
        
        # Apply grain
        self._render_grain(atmosphere_surface, width, height)
        
        # Apply distortion
        self._render_distortion(atmosphere_surface, width, height)
        
        # Apply flicker
        self._render_flicker(atmosphere_surface, width, height)
        
        # Apply color shift
        self._render_color_shift(atmosphere_surface, width, height)
        
        # Blit atmosphere surface
        surface.blit(atmosphere_surface, (0, 0))
    
    def _render_noise(self, surface: pygame.Surface, width: int, height: int):
        """Render visual noise."""
        intensity = self.parameters['noise_intensity'].value
        if intensity < 0.05:
            return
        
        alpha = int(intensity * 50)
        
        # Scale noise surface to screen size
        if self.noise_surface:
            scaled_noise = pygame.transform.scale(self.noise_surface, (width, height))
            scaled_noise.set_alpha(alpha)
            surface.blit(scaled_noise, (0, 0))
    
    def _render_vignette(self, surface: pygame.Surface, width: int, height: int):
        """Render vignette effect."""
        strength = self.parameters['vignette_strength'].value
        if strength < 0.05:
            return
        
        # Create vignette surface
        vignette_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        # Draw radial gradient for vignette
        center = (width // 2, height // 2)
        max_radius = math.sqrt(center[0]**2 + center[1]**2)
        
        for r in range(int(max_radius), 0, -5):
            alpha = int(strength * 255 * (1 - r / max_radius)**2)
            pygame.draw.circle(vignette_surface, (0, 0, 0, alpha), center, r)
        
        surface.blit(vignette_surface, (0, 0))
    
    def _render_grain(self, surface: pygame.Surface, width: int, height: int):
        """Render film grain effect."""
        density = self.parameters['grain_density'].value
        if density < 0.05:
            return
        
        # Number of grain particles
        num_particles = int(width * height * density * 0.001)
        
        for _ in range(num_particles):
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
            brightness = random.randint(50, 200)
            alpha = int(density * 100)
            surface.set_at((x, y), (brightness, brightness, brightness, alpha))
    
    def _render_distortion(self, surface: pygame.Surface, width: int, height: int):
        """Render distortion effect."""
        distortion_level = self.parameters['distortion_level'].value
        if distortion_level < 0.05:
            return
        
        # Apply subtle chromatic aberration
        alpha = int(distortion_level * 30)
        
        # Create offset surfaces
        offset = int(distortion_level * 5)
        
        # This is a simplified distortion - in a full implementation,
        # you'd use shader effects for proper chromatic aberration
        pass
    
    def _render_flicker(self, surface: pygame.Surface, width: int, height: int):
        """Render screen flicker effect."""
        if not self.is_flickering:
            return
        
        intensity = self.parameters['flicker_intensity'].value
        alpha = int(intensity * random.uniform(50, 150))
        
        flicker_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        flicker_surface.fill((255, 255, 255, alpha))
        surface.blit(flicker_surface, (0, 0))
    
    def _render_color_shift(self, surface: pygame.Surface, width: int, height: int):
        """Render color shift effect."""
        shift_amount = self.parameters['color_shift_amount'].value
        if shift_amount < 0.05:
            return
        
        # Calculate color shift based on phase
        shift_r = int(math.sin(self.color_shift_phase) * shift_amount * 30)
        shift_g = int(math.sin(self.color_shift_phase + math.pi/3) * shift_amount * 30)
        shift_b = int(math.sin(self.color_shift_phase + 2*math.pi/3) * shift_amount * 30)
        
        # Create color shift surface
        shift_surface = pygame.Surface((width, height), pygame.SRCALPHA)
        shift_surface.fill((shift_r, shift_g, shift_b, int(shift_amount * 50)))
        surface.blit(shift_surface, (0, 0))
    
    def get_breathing_value(self) -> float:
        """Get the current breathing value (0.0 to 1.0)."""
        return (math.sin(self.breathing_phase) + 1) / 2
    
    def apply_breathing_to_value(self, base_value: float, amplitude: float = 0.1) -> float:
        """Apply breathing effect to a value."""
        breathing = self.get_breathing_value()
        return base_value + (breathing - 0.5) * amplitude * 2
    
    def get_atmosphere_intensity(self) -> float:
        """Get overall atmosphere intensity."""
        intensities = [param.value for param in self.parameters.values()]
        return sum(intensities) / len(intensities)
    
    def trigger_sudden_atmosphere_surge(self, intensity: float = 0.5):
        """Trigger a sudden surge in atmosphere intensity."""
        for param in self.parameters.values():
            param.target_value = min(param.max_value, param.value + intensity)
    
    def calm_atmosphere(self, amount: float = 0.3):
        """Calm the atmosphere by reducing parameter targets."""
        for param in self.parameters.values():
            param.target_value = max(param.min_value, param.target_value - amount)
    
    def get_parameter_value(self, param_name: str) -> float:
        """Get the current value of a specific parameter."""
        if param_name in self.parameters:
            return self.parameters[param_name].value
        return 0.0
    
    def set_parameter_target(self, param_name: str, target: float):
        """Set the target value of a specific parameter."""
        if param_name in self.parameters:
            self.parameters[param_name].target_value = max(
                self.parameters[param_name].min_value,
                min(self.parameters[param_name].max_value, target)
            )
    
    def reset(self):
        """Reset atmosphere to baseline."""
        for param in self.parameters.values():
            param.target_value = 0.0
            param.value = 0.0
        
        self.current_phase = CognitivePhase.COHERENCE
        self.time_elapsed = 0.0
        self.breathing_phase = 0.0
        self.is_flickering = False
        self.color_shift_phase = 0.0
