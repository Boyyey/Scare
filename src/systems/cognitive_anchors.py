"""
Cognitive Anchor System
Implements the loss of cognitive anchor points.
Humans rely on anchors: map consistency, control response consistency, spatial memory,
predictable feedback loops. This system removes stability in small controlled doses.
"""

import pygame
import random
import math
from typing import Dict, Tuple, Optional, List
from dataclasses import dataclass, field
from enum import Enum


class AnchorType(Enum):
    """Types of cognitive anchors that can degrade."""
    MAP_CONSISTENCY = 0
    CONTROL_RESPONSE = 1
    SPATIAL_MEMORY = 2
    FEEDBACK_LOOP = 3
    TEMPORAL_STABILITY = 4
    CAUSAL_LINK = 5


@dataclass
class CognitiveAnchor:
    """A cognitive anchor point that provides stability."""
    anchor_type: AnchorType
    stability: float  # 1.0 = fully stable, 0.0 = completely unreliable
    degradation_rate: float
    recovery_rate: float
    last_affected: float = 0.0
    
    def degrade(self, amount: float):
        """Degrade the anchor by a given amount."""
        self.stability = max(0.0, self.stability - amount * self.degradation_rate)
        self.last_affected = pygame.time.get_ticks() / 1000.0
    
    def recover(self, dt: float):
        """Attempt to recover stability over time."""
        if self.stability < 1.0:
            self.stability = min(1.0, self.stability + self.recovery_rate * dt)


@dataclass
class InputModification:
    """A modification to be applied to user input."""
    original_key: int
    modified_key: Optional[int]
    delay: float  # Delay in seconds
    probability: float  # Chance of modification occurring
    modification_type: str  # 'delay', 'swap', 'ignore', 'duplicate'


class CognitiveAnchorSystem:
    """
    Manages the degradation of cognitive anchor points.
    Input sensitivity subtly changes, identical actions produce slightly different outcomes,
    previously reliable UI elements degrade in trustworthiness.
    """
    
    def __init__(self):
        # Initialize all cognitive anchors
        self.anchors = {
            AnchorType.MAP_CONSISTENCY: CognitiveAnchor(
                AnchorType.MAP_CONSISTENCY, 1.0, 0.02, 0.001
            ),
            AnchorType.CONTROL_RESPONSE: CognitiveAnchor(
                AnchorType.CONTROL_RESPONSE, 1.0, 0.03, 0.0005
            ),
            AnchorType.SPATIAL_MEMORY: CognitiveAnchor(
                AnchorType.SPATIAL_MEMORY, 1.0, 0.025, 0.0008
            ),
            AnchorType.FEEDBACK_LOOP: CognitiveAnchor(
                AnchorType.FEEDBACK_LOOP, 1.0, 0.02, 0.001
            ),
            AnchorType.TEMPORAL_STABILITY: CognitiveAnchor(
                AnchorType.TEMPORAL_STABILITY, 1.0, 0.015, 0.0012
            ),
            AnchorType.CAUSAL_LINK: CognitiveAnchor(
                AnchorType.CAUSAL_LINK, 1.0, 0.035, 0.0003
            )
        }
        
        # Input modification history
        self.input_history: List[Dict] = []
        self.max_input_history = 50
        
        # Key mapping for potential swaps
        self.key_swap_pairs = [
            (pygame.K_UP, pygame.K_DOWN),
            (pygame.K_LEFT, pygame.K_RIGHT),
            (pygame.K_w, pygame.K_s),
            (pygame.K_a, pygame.K_d),
            (pygame.K_1, pygame.K_2),
            (pygame.K_3, pygame.K_4)
        ]
        
        # Response consistency tracking
        self.response_history: Dict[int, List] = {}
        
        # Feedback loop reliability
        self.feedback_reliability = 1.0
        
    def process_input(self, event: pygame.event.Event, anchor_stability: float) -> Optional[pygame.event.Event]:
        """
        Process input through cognitive anchor degradation.
        Returns modified event or None if input should be ignored.
        """
        if event.type != pygame.KEYDOWN:
            return event
        
        control_anchor = self.anchors[AnchorType.CONTROL_RESPONSE]
        temporal_anchor = self.anchors[AnchorType.TEMPORAL_STABILITY]
        
        # Calculate modification probability based on anchor stability
        modification_prob = (1.0 - control_anchor.stability) * 0.3
        
        # Check if input should be modified
        if random.random() < modification_prob:
            modification_type = self._determine_modification_type(
                control_anchor.stability,
                temporal_anchor.stability
            )
            
            modified_event = self._apply_modification(event, modification_type)
            
            # Record modification
            self.input_history.append({
                'original': event.key,
                'modified': modified_event.key if modified_event else None,
                'type': modification_type,
                'time': pygame.time.get_ticks() / 1000.0
            })
            
            if len(self.input_history) > self.max_input_history:
                self.input_history.pop(0)
            
            # Degrade control response anchor
            control_anchor.degrade(0.01)
            
            return modified_event
        
        # Record normal input
        self.input_history.append({
            'original': event.key,
            'modified': event.key,
            'type': 'none',
            'time': pygame.time.get_ticks() / 1000.0
        })
        
        if len(self.input_history) > self.max_input_history:
            self.input_history.pop(0)
        
        return event
    
    def _determine_modification_type(self, control_stability: float, temporal_stability: float) -> str:
        """Determine what type of input modification to apply."""
        modification_options = ['delay', 'swap', 'ignore', 'duplicate']
        weights = [
            0.3 * (1 - temporal_stability),  # delay
            0.4 * (1 - control_stability),    # swap
            0.2 * (1 - control_stability),    # ignore
            0.1 * (1 - control_stability)     # duplicate
        ]
        
        return random.choices(modification_options, weights=weights)[0]
    
    def _apply_modification(self, event: pygame.event.Event, modification_type: str) -> Optional[pygame.event.Event]:
        """Apply a specific modification to an input event."""
        if modification_type == 'ignore':
            # Input is ignored
            return None
        
        elif modification_type == 'swap':
            # Swap with related key
            for pair in self.key_swap_pairs:
                if event.key in pair:
                    other_key = pair[1] if event.key == pair[0] else pair[0]
                    return pygame.event.Event(pygame.KEYDOWN, {'key': other_key})
            return event
        
        elif modification_type == 'delay':
            # Input is delayed (not implemented in this simple version)
            # In a full implementation, this would queue the input
            return event
        
        elif modification_type == 'duplicate':
            # Input is duplicated (not implemented in this simple version)
            # In a full implementation, this would add a duplicate event
            return event
        
        return event
    
    def get_response_consistency(self, action_id: int) -> float:
        """
        Get the consistency of responses for a given action.
        Identical actions produce slightly different outcomes as anchors degrade.
        """
        feedback_anchor = self.anchors[AnchorType.FEEDBACK_LOOP]
        
        if action_id not in self.response_history:
            self.response_history[action_id] = []
        
        # Calculate consistency based on anchor stability
        base_consistency = feedback_anchor.stability
        
        # Add some variance
        variance = (1.0 - base_consistency) * 0.2
        consistency = base_consistency + random.uniform(-variance, variance)
        
        # Record this response
        self.response_history[action_id].append(consistency)
        
        # Keep history manageable
        if len(self.response_history[action_id]) > 20:
            self.response_history[action_id].pop(0)
        
        return max(0.0, min(1.0, consistency))
    
    def get_spatial_memory_reliability(self, position: Tuple[float, float]) -> float:
        """
        Get the reliability of spatial memory at a given position.
        Spatial memory degrades over time and with interaction.
        """
        spatial_anchor = self.anchors[AnchorType.SPATIAL_MEMORY]
        
        # Base reliability from anchor
        reliability = spatial_anchor.stability
        
        # Add position-based variance
        position_hash = hash(position) % 1000 / 1000.0
        variance = (1.0 - reliability) * 0.15
        reliability += position_hash * variance
        
        return max(0.0, min(1.0, reliability))
    
    def get_map_consistency(self, region: str) -> float:
        """
        Get the consistency of a map region.
        Map consistency degrades, making spatial relationships unreliable.
        """
        map_anchor = self.anchors[AnchorType.MAP_CONSISTENCY]
        
        # Base consistency from anchor
        consistency = map_anchor.stability
        
        # Add region-based variance
        region_hash = hash(region) % 1000 / 1000.0
        variance = (1.0 - consistency) * 0.1
        consistency += region_hash * variance
        
        return max(0.0, min(1.0, consistency))
    
    def get_causal_link_strength(self, cause_id: int, effect_id: int) -> float:
        """
        Get the strength of a causal link between cause and effect.
        Causal links degrade, making cause-effect relationships unclear.
        """
        causal_anchor = self.anchors[AnchorType.CAUSAL_LINK]
        
        # Base strength from anchor
        strength = causal_anchor.stability
        
        # Add link-specific variance
        link_hash = hash((cause_id, effect_id)) % 1000 / 1000.0
        variance = (1.0 - strength) * 0.2
        strength += link_hash * variance
        
        return max(0.0, min(1.0, strength))
    
    def degrade_anchors(self, amount: float):
        """Degrade all anchors by a given amount."""
        for anchor in self.anchors.values():
            anchor.degrade(amount)
    
    def update_anchors(self, dt: float):
        """Update all anchors, allowing for slow recovery."""
        for anchor in self.anchors.values():
            anchor.recover(dt)
    
    def get_overall_stability(self) -> float:
        """Get the overall cognitive anchor stability."""
        stabilities = [anchor.stability for anchor in self.anchors.values()]
        return sum(stabilities) / len(stabilities)
    
    def get_most_degraded_anchor(self) -> Tuple[AnchorType, float]:
        """Get the most degraded anchor type and its stability."""
        most_degraded = min(self.anchors.items(), key=lambda x: x[1].stability)
        return most_degraded
    
    def force_anchor_degradation(self, anchor_type: AnchorType, amount: float):
        """Force degradation of a specific anchor."""
        if anchor_type in self.anchors:
            self.anchors[anchor_type].degrade(amount)
    
    def restore_anchor(self, anchor_type: AnchorType, amount: float):
        """Attempt to restore a specific anchor."""
        if anchor_type in self.anchors:
            self.anchors[anchor_type].stability = min(1.0, 
                self.anchors[anchor_type].stability + amount)
    
    def get_input_reliability_report(self) -> Dict:
        """Get a report on input reliability."""
        if not self.input_history:
            return {'reliability': 1.0, 'modifications': 0}
        
        modifications = sum(1 for entry in self.input_history if entry['type'] != 'none')
        reliability = 1.0 - (modifications / len(self.input_history))
        
        # Count modification types
        modification_counts = {}
        for entry in self.input_history:
            mod_type = entry['type']
            modification_counts[mod_type] = modification_counts.get(mod_type, 0) + 1
        
        return {
            'reliability': reliability,
            'modifications': modifications,
            'total_inputs': len(self.input_history),
            'modification_counts': modification_counts
        }
    
    def simulate_action_outcome(self, action_id: int, base_outcome: float) -> float:
        """
        Simulate an action outcome with degraded consistency.
        Identical actions produce slightly different outcomes.
        """
        consistency = self.get_response_consistency(action_id)
        
        # Apply variance based on consistency
        variance = (1.0 - consistency) * 0.3
        outcome = base_outcome + random.uniform(-variance, variance)
        
        return max(0.0, min(1.0, outcome))
    
    def check_anchor_collapse(self) -> bool:
        """Check if any anchor has collapsed (stability near 0)."""
        for anchor in self.anchors.values():
            if anchor.stability < 0.1:
                return True
        return False
    
    def get_anchor_status(self, anchor_type: AnchorType) -> Dict:
        """Get detailed status of a specific anchor."""
        if anchor_type not in self.anchors:
            return {'error': 'Anchor not found'}
        
        anchor = self.anchors[anchor_type]
        return {
            'type': anchor_type.name,
            'stability': anchor.stability,
            'degradation_rate': anchor.degradation_rate,
            'recovery_rate': anchor.recovery_rate,
            'last_affected': anchor.last_affected,
            'status': 'stable' if anchor.stability > 0.7 else 
                      'degrading' if anchor.stability > 0.3 else 'critical'
        }
