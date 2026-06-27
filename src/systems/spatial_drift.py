"""
Spatial Drift System
Implements drift-based reality where everything is in constant slow conceptual drift.
Paths slightly reorient over time, spatial logic is consistent locally but inconsistent globally,
and systems "almost obey rules" but never fully commit.
"""

import pygame
import random
import math
from typing import List, Tuple, Dict, Optional
from dataclasses import dataclass
from enum import Enum


class DriftType(Enum):
    """Types of spatial drift that can occur."""
    POSITIONAL = 0      # Objects slowly move
    ROTATIONAL = 1      # Objects slowly rotate
    SCALING = 2         # Objects slowly change size
    TOPOLOGICAL = 3     # Spatial relationships change
    PERCEPTUAL = 4      # How objects are perceived changes


@dataclass
class DriftNode:
    """A point in space that can drift."""
    original_position: Tuple[float, float]
    current_position: Tuple[float, float]
    drift_velocity: Tuple[float, float]
    drift_phase: float
    drift_amplitude: float
    drift_type: DriftType
    
    def update(self, intensity: float, time_delta: float):
        """Update the drift node based on intensity and time."""
        # Calculate drift based on sine wave for smooth movement
        phase_shift = time_delta * 0.5 * intensity
        new_phase = self.drift_phase + phase_shift
        
        drift_x = math.sin(new_phase) * self.drift_amplitude * intensity
        drift_y = math.cos(new_phase * 0.7) * self.drift_amplitude * intensity
        
        self.current_position = (
            self.original_position[0] + drift_x,
            self.original_position[1] + drift_y
        )
        
        self.drift_phase = new_phase


class SpatialDriftSystem:
    """
    Manages spatial drift throughout the game world.
    Nothing breaks loudly - everything slides.
    """
    
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        
        # Create a grid of drift nodes
        self.grid_size = 50
        self.drift_nodes = self._create_drift_grid()
        
        # Movement tracking for player interaction
        self.movement_history: List[Tuple[Tuple[int, int], float]] = []
        self.max_movement_history = 100
        
        # Global drift parameters
        self.global_drift_intensity = 0.0
        self.local_consistency = 1.0  # High locally, low globally
        self.global_consistency = 0.7  # Lower globally
        
        # Spatial anchor points (rare stable locations)
        self.spatial_anchors = self._generate_spatial_anchors(5)
        
        # Drift patterns
        self.drift_patterns = self._generate_drift_patterns()
        
    def _create_drift_grid(self) -> List[List[DriftNode]]:
        """Create a grid of drift nodes covering the screen."""
        nodes = []
        
        for y in range(0, self.height + self.grid_size, self.grid_size):
            row = []
            for x in range(0, self.width + self.grid_size, self.grid_size):
                node = DriftNode(
                    original_position=(float(x), float(y)),
                    current_position=(float(x), float(y)),
                    drift_velocity=(random.uniform(-1, 1), random.uniform(-1, 1)),
                    drift_phase=random.uniform(0, math.pi * 2),
                    drift_amplitude=random.uniform(5, 20),
                    drift_type=random.choice(list(DriftType))
                )
                row.append(node)
            nodes.append(row)
        
        return nodes
    
    def _generate_spatial_anchors(self, count: int) -> List[Tuple[float, float]]:
        """Generate rare spatial anchor points that remain more stable."""
        anchors = []
        for _ in range(count):
            anchor = (
                random.uniform(100, self.width - 100),
                random.uniform(100, self.height - 100)
            )
            anchors.append(anchor)
        return anchors
    
    def _generate_drift_patterns(self) -> List[Dict]:
        """Generate different drift patterns for variety."""
        patterns = [
            {'type': 'wave', 'direction': (1, 0), 'frequency': 0.5},
            {'type': 'wave', 'direction': (0, 1), 'frequency': 0.3},
            {'type': 'radial', 'center': (0.5, 0.5), 'frequency': 0.4},
            {'type': 'turbulent', 'intensity': 1.0},
            {'type': 'convergent', 'target': (0.5, 0.5), 'strength': 0.5}
        ]
        return patterns
    
    def register_movement(self, position: Tuple[int, int], intensity: float):
        """Register player movement to influence spatial drift."""
        self.movement_history.append((position, intensity))
        
        if len(self.movement_history) > self.max_movement_history:
            self.movement_history.pop(0)
        
        # Movement increases local drift temporarily
        self._influence_local_drift(position, intensity)
    
    def _influence_local_drift(self, position: Tuple[int, int], intensity: float):
        """Influence drift nodes near the player's movement."""
        influence_radius = 100
        
        for row in self.drift_nodes:
            for node in row:
                distance = math.sqrt(
                    (node.current_position[0] - position[0]) ** 2 +
                    (node.current_position[1] - position[1]) ** 2
                )
                
                if distance < influence_radius:
                    # Add temporary drift velocity
                    influence_factor = (1 - distance / influence_radius) * intensity
                    node.drift_amplitude += influence_factor * 2
                    node.drift_amplitude = min(node.drift_amplitude, 50)
    
    def apply_drift(self, position: Tuple[float, float], intensity: float) -> Tuple[float, float]:
        """
        Apply spatial drift to a position.
        Returns the drifted position.
        """
        # Find nearby drift nodes
        grid_x = int(position[0] // self.grid_size)
        grid_y = int(position[1] // self.grid_size)
        
        # Get drift from nearby nodes (local consistency)
        drift_x = 0.0
        drift_y = 0.0
        weight_sum = 0.0
        
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                ny = grid_y + dy
                nx = grid_x + dx
                
                if 0 <= ny < len(self.drift_nodes) and 0 <= nx < len(self.drift_nodes[0]):
                    node = self.drift_nodes[ny][nx]
                    
                    # Calculate weight based on distance
                    node_distance = math.sqrt(
                        (node.current_position[0] - position[0]) ** 2 +
                        (node.current_position[1] - position[1]) ** 2
                    )
                    weight = max(0, 1 - node_distance / self.grid_size)
                    
                    # Apply drift
                    node_drift_x = node.current_position[0] - node.original_position[0]
                    node_drift_y = node.current_position[1] - node.original_position[1]
                    
                    drift_x += node_drift_x * weight
                    drift_y += node_drift_y * weight
                    weight_sum += weight
        
        if weight_sum > 0:
            drift_x /= weight_sum
            drift_y /= weight_sum
        
        # Apply global drift (lower consistency)
        global_drift_x = math.sin(pygame.time.get_ticks() * 0.001 * intensity) * 10 * intensity
        global_drift_y = math.cos(pygame.time.get_ticks() * 0.0013 * intensity) * 10 * intensity
        
        # Check if near spatial anchor (more stable)
        near_anchor = False
        for anchor in self.spatial_anchors:
            anchor_distance = math.sqrt(
                (anchor[0] - position[0]) ** 2 +
                (anchor[1] - position[1]) ** 2
            )
            if anchor_distance < 50:
                near_anchor = True
                break
        
        if near_anchor:
            # Reduce drift near anchors
            drift_x *= 0.3
            drift_y *= 0.3
            global_drift_x *= 0.3
            global_drift_y *= 0.3
        
        # Combine local and global drift
        final_drift_x = drift_x * self.local_consistency + global_drift_x * self.global_consistency
        final_drift_y = drift_y * self.local_consistency + global_drift_y * self.global_consistency
        
        return (
            position[0] + final_drift_x * intensity,
            position[1] + final_drift_y * intensity
        )
    
    def update(self, intensity: float):
        """Update all drift nodes."""
        self.global_drift_intensity = intensity
        time_delta = 0.016  # Approximate for 60 FPS
        
        for row in self.drift_nodes:
            for node in row:
                node.update(intensity, time_delta)
                
                # Slowly return to original position (elasticity)
                if intensity < 0.3:
                    node.current_position = (
                        node.current_position[0] * 0.99 + node.original_position[0] * 0.01,
                        node.current_position[1] * 0.99 + node.original_position[1] * 0.01
                    )
    
    def render(self, surface: pygame.Surface, color: Tuple[int, int, int], intensity: float):
        """Render the spatial drift patterns."""
        if intensity < 0.1:
            return
        
        # Render drift field visualization
        alpha = int(intensity * 30)
        drift_color = (*color, alpha)
        
        # Create a surface for alpha blending
        drift_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        
        # Render connections between nearby drift nodes
        for y in range(len(self.drift_nodes) - 1):
            for x in range(len(self.drift_nodes[y]) - 1):
                node = self.drift_nodes[y][x]
                node_right = self.drift_nodes[y][x + 1]
                node_down = self.drift_nodes[y + 1][x]
                
                # Calculate drift magnitude
                drift_mag = math.sqrt(
                    (node.current_position[0] - node.original_position[0]) ** 2 +
                    (node.current_position[1] - node.original_position[1]) ** 2
                )
                
                if drift_mag > 1:
                    line_alpha = min(255, int(drift_mag * 10 * intensity))
                    line_color = (*color[:3], line_alpha)
                    
                    # Draw lines to show distortion
                    pygame.draw.line(
                        drift_surface,
                        line_color,
                        node.current_position,
                        node_right.current_position,
                        1
                    )
                    pygame.draw.line(
                        drift_surface,
                        line_color,
                        node.current_position,
                        node_down.current_position,
                        1
                    )
        
        # Render spatial anchors
        for anchor in self.spatial_anchors:
            anchor_alpha = int(50 * (1 - intensity * 0.5))
            anchor_color = (color[0] + 30, color[1] + 30, color[2] + 30, anchor_alpha)
            pygame.draw.circle(drift_surface, anchor_color, (int(anchor[0]), int(anchor[1])), 20, 1)
        
        surface.blit(drift_surface, (0, 0))
    
    def get_local_consistency(self, position: Tuple[float, float]) -> float:
        """
        Get the local spatial consistency at a position.
        Higher values mean more stable spatial relationships.
        """
        # Check distance to nearest anchor
        min_anchor_distance = float('inf')
        for anchor in self.spatial_anchors:
            distance = math.sqrt(
                (anchor[0] - position[0]) ** 2 +
                (anchor[1] - position[1]) ** 2
            )
            min_anchor_distance = min(min_anchor_distance, distance)
        
        # Closer to anchor = higher consistency
        anchor_consistency = max(0.5, 1.0 - min_anchor_distance / 300)
        
        # Combine with global consistency
        return (anchor_consistency + self.local_consistency) / 2
    
    def apply_topological_drift(self, connections: List[Tuple[int, int]], intensity: float) -> List[Tuple[int, int]]:
        """
        Apply topological drift to connections between elements.
        Spatial relationships change subtly.
        """
        if intensity < 0.2:
            return connections
        
        drifted_connections = []
        
        for connection in connections:
            # Chance to break or modify connection
            if random.random() < intensity * 0.1:
                # Break connection
                continue
            elif random.random() < intensity * 0.05:
                # Swap connection
                if len(connections) > 1:
                    new_connection = random.choice(connections)
                    drifted_connections.append(new_connection)
                else:
                    drifted_connections.append(connection)
            else:
                drifted_connections.append(connection)
        
        return drifted_connections
    
    def get_perceptual_drift(self, base_value: float, position: Tuple[float, float], intensity: float) -> float:
        """
        Get perceptual drift at a position.
        How objects are perceived changes based on location and intensity.
        """
        local_consistency = self.get_local_consistency(position)
        perceptual_drift = (1 - local_consistency) * intensity
        
        drift_amount = random.uniform(-perceptual_drift, perceptual_drift)
        return base_value + drift_amount * base_value
