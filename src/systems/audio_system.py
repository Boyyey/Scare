"""
Audio System
Handles ambient audio and atmospheric sounds for the horror experience.
"""

from ursina import *
import random
import math


class AudioSystem:
    """
    Manages atmospheric audio for the horror jungle.
    Creates ambient sounds that enhance the feeling of isolation and dread.
    """
    
    def __init__(self):
        # Audio sources
        self.ambient_sound = None
        self.wind_sound = None
        self.creature_sounds = []
        
        # Audio parameters
        self.master_volume = 0.5
        self.ambient_volume = 0.3
        self.wind_volume = 0.2
        
        # Sound timing
        self.creature_sound_interval = random.uniform(15, 30)
        self.last_creature_sound = 0
        
        # Initialize audio
        self.initialize_audio()
        
    def initialize_audio(self):
        """Initialize audio system."""
        # Note: In a full implementation, you would load actual audio files
        # For now, we'll set up the structure for procedural audio generation
        # or placeholder sounds
        
        # Ambient drone (would be an actual audio file)
        # self.ambient_sound = Audio('assets/audio/ambient_drone.ogg', loop=True, volume=self.ambient_volume)
        
        # Wind sounds
        # self.wind_sound = Audio('assets/audio/wind.ogg', loop=True, volume=self.wind_volume)
        
        pass
    
    def update(self, dt: float):
        """Update audio system each frame."""
        # Update creature sound timing
        self.last_creature_sound += dt
        
        # Random creature sounds for horror effect
        if self.last_creature_sound >= self.creature_sound_interval:
            self.play_creature_sound()
            self.last_creature_sound = 0
            self.creature_sound_interval = random.uniform(15, 40)
    
    def play_creature_sound(self):
        """Play a random creature sound."""
        # In a full implementation, this would play actual audio files
        # For now, we'll just log the event
        # creature_sounds = ['assets/audio/creature1.ogg', 'assets/audio/creature2.ogg']
        # sound = random.choice(creature_sounds)
        # Audio(sound, volume=0.4)
        pass
    
    def set_master_volume(self, volume: float):
        """Set the master volume."""
        self.master_volume = max(0.0, min(1.0, volume))
    
    def set_ambient_volume(self, volume: float):
        """Set the ambient sound volume."""
        self.ambient_volume = max(0.0, min(1.0, volume))
        if self.ambient_sound:
            self.ambient_sound.volume = self.ambient_volume * self.master_volume
    
    def set_wind_volume(self, volume: float):
        """Set the wind sound volume."""
        self.wind_volume = max(0.0, min(1.0, volume))
        if self.wind_sound:
            self.wind_sound.volume = self.wind_volume * self.master_volume
    
    def play_ambient(self):
        """Start playing ambient sounds."""
        if self.ambient_sound:
            self.ambient_sound.play()
        if self.wind_sound:
            self.wind_sound.play()
    
    def stop_ambient(self):
        """Stop playing ambient sounds."""
        if self.ambient_sound:
            self.ambient_sound.stop()
        if self.wind_sound:
            self.wind_sound.stop()
    
    def trigger_scare_sound(self):
        """Play a scare sound for horror effect."""
        # In a full implementation, this would play a sudden loud sound
        # Audio('assets/audio/scare.ogg', volume=0.8)
        pass
