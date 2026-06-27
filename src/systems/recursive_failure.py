"""
Recursive Interpretation Failure System
Implements the recursive interpretation failure mechanic.
The player tries to interpret what is happening, but every interpretation becomes slightly invalid later,
no explanation persists, and even "patterns" dissolve before confirmation.
Cognition becomes self-undermining.
"""

import pygame
import random
import math
from typing import List, Dict, Tuple, Optional, Set
from dataclasses import dataclass, field
from enum import Enum


class InterpretationState(Enum):
    """States of player interpretation."""
    FORMING = 0          # Player is forming an interpretation
    HELD = 1             # Interpretation is held as valid
    QUESTIONING = 2      # Interpretation is being questioned
    DISSOLVING = 3       # Interpretation is dissolving
    INVALIDATED = 4      # Interpretation has been invalidated


@dataclass
class Interpretation:
    """A player's interpretation of game elements."""
    id: int
    content: str
    confidence: float  # How confident the player is in this interpretation
    validity: float    # How valid this interpretation actually is
    state: InterpretationState
    formation_time: float
    invalidation_time: Optional[float] = None
    related_elements: Set[int] = field(default_factory=set)
    
    def age(self, current_time: float) -> float:
        """Get the age of this interpretation."""
        return current_time - self.formation_time
    
    def is_stale(self, current_time: float, max_age: float = 30.0) -> bool:
        """Check if this interpretation is stale."""
        return self.age(current_time) > max_age


@dataclass
class Pattern:
    """A pattern the player tries to identify."""
    id: int
    elements: List[int]
    description: str
    confidence: float
    stability: float  # How stable this pattern is
    confirmation_count: int
    refutation_count: int
    
    def add_confirmation(self):
        """Add a confirmation of this pattern."""
        self.confirmation_count += 1
        self.confidence = min(1.0, self.confidence + 0.1)
    
    def add_refutation(self):
        """Add a refutation of this pattern."""
        self.refutation_count += 1
        self.confidence = max(0.0, self.confidence - 0.15)
        self.stability = max(0.0, self.stability - 0.1)


@dataclass
class FailurePattern:
    """A visual pattern representing interpretation failure."""
    pattern_type: str
    position: Tuple[float, float]
    intensity: float
    phase: float
    lifetime: float
    max_lifetime: float


class RecursiveFailureSystem:
    """
    Manages recursive interpretation failure.
    Every interpretation becomes slightly invalid later, no explanation persists,
    and even "patterns" dissolve before confirmation.
    """
    
    def __init__(self):
        # Player interpretations
        self.interpretations: List[Interpretation] = []
        self.next_interpretation_id = 0
        
        # Patterns the player tries to identify
        self.patterns: List[Pattern] = []
        self.next_pattern_id = 0
        
        # Visual failure patterns
        self.failure_patterns: List[FailurePattern] = []
        
        # Interpretation history
        self.interpretation_history: List[Dict] = []
        self.max_history = 100
        
        # System parameters
        self.interpretation_decay_rate = 0.01
        self.pattern_dissolution_rate = 0.02
        self.confidence_erosion_rate = 0.005
        
        # Interaction tracking
        self.interaction_positions: List[Tuple[float, float]] = []
        self.max_interactions = 50
        
    def register_interaction(self, position: Tuple[float, float], interpretation_confidence: float):
        """Register a player interaction that may form interpretations."""
        self.interaction_positions.append(position)
        
        if len(self.interaction_positions) > self.max_interactions:
            self.interaction_positions.pop(0)
        
        # Chance to form a new interpretation
        if random.random() < interpretation_confidence * 0.3:
            self._form_interpretation(position, interpretation_confidence)
        
        # Chance to identify a pattern
        if len(self.interaction_positions) >= 3:
            if random.random() < interpretation_confidence * 0.2:
                self._identify_pattern()
    
    def _form_interpretation(self, position: Tuple[float, float], base_confidence: float):
        """Form a new interpretation based on interaction."""
        interpretation_templates = [
            "The structure responds to {action}",
            "This area is {state}",
            "The pattern indicates {implication}",
            "Interaction causes {effect}",
            "The meaning is {quality}",
            "This represents {concept}"
        ]
        
        actions = ["movement", "attention", "interaction", "observation", "engagement"]
        states = ["stable", "unstable", "shifting", "dissolving", "emerging"]
        implications = ["order", "chaos", "meaning", "emptiness", "transition"]
        effects = ["stabilization", "degradation", "transformation", "revelation", "obfuscation"]
        qualities = ["clear", "ambiguous", "hidden", "fragmented", "incomplete"]
        concepts = ["structure", "entropy", "meaning", "perception", "reality"]
        
        template = random.choice(interpretation_templates)
        content = template.format(
            action=random.choice(actions),
            state=random.choice(states),
            implication=random.choice(implications),
            effect=random.choice(effects),
            quality=random.choice(qualities),
            concept=random.choice(concepts)
        )
        
        # Initial validity is uncertain
        validity = random.uniform(0.3, 0.7)
        
        interpretation = Interpretation(
            id=self.next_interpretation_id,
            content=content,
            confidence=base_confidence * random.uniform(0.8, 1.0),
            validity=validity,
            state=InterpretationState.FORMING,
            formation_time=pygame.time.get_ticks() / 1000.0
        )
        
        self.interpretations.append(interpretation)
        self.next_interpretation_id += 1
        
        # Record in history
        self.interpretation_history.append({
            'type': 'formation',
            'interpretation_id': interpretation.id,
            'content': content,
            'time': interpretation.formation_time
        })
    
    def _identify_pattern(self):
        """Identify a pattern from recent interactions."""
        if len(self.interaction_positions) < 3:
            return
        
        # Select recent interactions
        recent_interactions = self.interaction_positions[-5:]
        
        pattern_descriptions = [
            "Circular movement pattern",
            "Linear progression",
            "Radial distribution",
            "Cluster formation",
            "Spiral trajectory",
            "Oscillating behavior"
        ]
        
        pattern = Pattern(
            id=self.next_pattern_id,
            elements=[id(hash(pos)) for pos in recent_interactions],
            description=random.choice(pattern_descriptions),
            confidence=random.uniform(0.4, 0.7),
            stability=random.uniform(0.5, 0.8),
            confirmation_count=1,
            refutation_count=0
        )
        
        self.patterns.append(pattern)
        self.next_pattern_id += 1
    
    def update(self, dt: float, current_time: float):
        """Update all interpretations and patterns."""
        # Update interpretations
        for interpretation in self.interpretations[:]:
            self._update_interpretation(interpretation, current_time, dt)
            
            # Remove invalidated interpretations
            if interpretation.state == InterpretationState.INVALIDATED:
                if interpretation.invalidation_time and \
                   current_time - interpretation.invalidation_time > 5.0:
                    self.interpretations.remove(interpretation)
        
        # Update patterns
        for pattern in self.patterns[:]:
            self._update_pattern(pattern, dt)
            
            # Remove dissolved patterns
            if pattern.stability < 0.1:
                self.patterns.remove(pattern)
        
        # Update visual failure patterns
        for failure_pattern in self.failure_patterns[:]:
            failure_pattern.lifetime += dt
            failure_pattern.phase += dt * 2.0
            
            if failure_pattern.lifetime >= failure_pattern.max_lifetime:
                self.failure_patterns.remove(failure_pattern)
    
    def _update_interpretation(self, interpretation: Interpretation, current_time: float, dt: float):
        """Update a single interpretation."""
        age = interpretation.age(current_time)
        
        # Interpretations naturally degrade over time
        interpretation.confidence = max(0.0, 
            interpretation.confidence - self.confidence_erosion_rate * dt)
        
        # Validity decreases as interpretation ages
        interpretation.validity = max(0.0, 
            interpretation.validity - self.interpretation_decay_rate * dt)
        
        # State transitions
        if interpretation.state == InterpretationState.FORMING:
            if age > 2.0:
                interpretation.state = InterpretationState.HELD
        
        elif interpretation.state == InterpretationState.HELD:
            if age > 10.0 or interpretation.validity < 0.5:
                interpretation.state = InterpretationState.QUESTIONING
        
        elif interpretation.state == InterpretationState.QUESTIONING:
            if interpretation.validity < 0.3:
                interpretation.state = InterpretationState.DISSOLVING
            elif interpretation.confidence > 0.6:
                interpretation.state = InterpretationState.HELD
        
        elif interpretation.state == InterpretationState.DISSOLVING:
            interpretation.validity = max(0.0, interpretation.validity - dt * 0.1)
            if interpretation.validity < 0.1:
                interpretation.state = InterpretationState.INVALIDATED
                interpretation.invalidation_time = current_time
                
                # Record invalidation
                self.interpretation_history.append({
                    'type': 'invalidation',
                    'interpretation_id': interpretation.id,
                    'content': interpretation.content,
                    'time': current_time
                })
    
    def _update_pattern(self, pattern: Pattern, dt: float):
        """Update a single pattern."""
        # Patterns naturally dissolve over time
        pattern.stability = max(0.0, 
            pattern.stability - self.pattern_dissolution_rate * dt)
        
        # Confidence erodes with stability
        pattern.confidence = min(pattern.confidence, pattern.stability)
        
        # Random refutations occur
        if random.random() < 0.01 * (1.0 - pattern.stability):
            pattern.add_refutation()
    
    def invalidate_random_interpretation(self):
        """Force invalidation of a random held interpretation."""
        held_interpretations = [i for i in self.interpretations 
                                if i.state == InterpretationState.HELD]
        
        if held_interpretations:
            interpretation = random.choice(held_interpretations)
            interpretation.state = InterpretationState.INVALIDATED
            interpretation.invalidation_time = pygame.time.get_ticks() / 1000.0
    
    def dissolve_random_pattern(self):
        """Force dissolution of a random pattern."""
        if self.patterns:
            pattern = random.choice(self.patterns)
            pattern.stability = max(0.0, pattern.stability - 0.3)
            pattern.confidence = max(0.0, pattern.confidence - 0.2)
    
    def generate_failure_patterns(self, width: int, height: int, 
                                  interpretation_confidence: float) -> List[FailurePattern]:
        """Generate visual failure patterns based on interpretation confidence."""
        patterns = []
        
        if interpretation_confidence > 0.7:
            return patterns
        
        # Number of patterns increases as confidence decreases
        num_patterns = int((1.0 - interpretation_confidence) * 5)
        
        for _ in range(num_patterns):
            pattern_type = random.choice(['circular', 'linear', 'radial', 'noise'])
            position = (
                random.uniform(0, width),
                random.uniform(0, height)
            )
            intensity = (1.0 - interpretation_confidence) * random.uniform(0.5, 1.0)
            phase = random.uniform(0, math.pi * 2)
            lifetime = 0.0
            max_lifetime = random.uniform(2.0, 5.0)
            
            pattern = FailurePattern(
                pattern_type=pattern_type,
                position=position,
                intensity=intensity,
                phase=phase,
                lifetime=lifetime,
                max_lifetime=max_lifetime
            )
            
            self.failure_patterns.append(pattern)
            patterns.append(pattern)
        
        return patterns
    
    def render_pattern(self, surface: pygame.Surface, pattern: FailurePattern, 
                      color: Tuple[int, int, int]):
        """Render a visual failure pattern."""
        alpha = int(255 * pattern.intensity * (1 - pattern.lifetime / pattern.max_lifetime))
        render_color = (*color, alpha)
        
        pattern_surface = pygame.Surface((200, 200), pygame.SRCALPHA)
        
        if pattern.pattern_type == 'circular':
            center = (100, 100)
            radius = 50 + math.sin(pattern.phase) * 20
            pygame.draw.circle(pattern_surface, render_color, center, int(radius), 2)
            
            # Add secondary circles
            for i in range(3):
                offset_radius = radius + (i + 1) * 15
                offset_alpha = alpha // (i + 2)
                offset_color = (*color, offset_alpha)
                pygame.draw.circle(pattern_surface, offset_color, center, int(offset_radius), 1)
        
        elif pattern.pattern_type == 'linear':
            start_x = 0
            end_x = 200
            y = 100 + math.sin(pattern.phase) * 30
            pygame.draw.line(pattern_surface, render_color, (start_x, y), (end_x, y), 2)
            
            # Add parallel lines
            for i in range(3):
                offset_y = y + (i + 1) * 20 * (1 if i % 2 == 0 else -1)
                offset_alpha = alpha // (i + 2)
                offset_color = (*color, offset_alpha)
                pygame.draw.line(pattern_surface, offset_color, (start_x, offset_y), (end_x, offset_y), 1)
        
        elif pattern.pattern_type == 'radial':
            center = (100, 100)
            num_lines = 8
            for i in range(num_lines):
                angle = (i / num_lines) * math.pi * 2 + pattern.phase
                end_x = center[0] + math.cos(angle) * 80
                end_y = center[1] + math.sin(angle) * 80
                pygame.draw.line(pattern_surface, render_color, center, (end_x, end_y), 1)
        
        elif pattern.pattern_type == 'noise':
            # Random noise pattern
            for _ in range(50):
                x = random.randint(0, 200)
                y = random.randint(0, 200)
                noise_alpha = random.randint(0, alpha)
                noise_color = (*color, noise_alpha)
                pygame.draw.circle(pattern_surface, noise_color, (x, y), 1)
        
        # Blit pattern surface centered at position
        surface.blit(pattern_surface, 
                    (pattern.position[0] - 100, pattern.position[1] - 100))
    
    def get_interpretation_summary(self) -> Dict:
        """Get a summary of current interpretations."""
        if not self.interpretations:
            return {'count': 0, 'active': 0, 'avg_confidence': 0.0}
        
        active_interpretations = [i for i in self.interpretations 
                                  if i.state != InterpretationState.INVALIDATED]
        
        avg_confidence = sum(i.confidence for i in active_interpretations) / len(active_interpretations) if active_interpretations else 0.0
        
        return {
            'count': len(self.interpretations),
            'active': len(active_interpretations),
            'avg_confidence': avg_confidence,
            'states': {state.name: sum(1 for i in self.interpretations if i.state == state) 
                      for state in InterpretationState}
        }
    
    def get_pattern_summary(self) -> Dict:
        """Get a summary of identified patterns."""
        if not self.patterns:
            return {'count': 0, 'avg_confidence': 0.0, 'avg_stability': 0.0}
        
        avg_confidence = sum(p.confidence for p in self.patterns) / len(self.patterns)
        avg_stability = sum(p.stability for p in self.patterns) / len(self.patterns)
        
        return {
            'count': len(self.patterns),
            'avg_confidence': avg_confidence,
            'avg_stability': avg_stability,
            'total_confirmations': sum(p.confirmation_count for p in self.patterns),
            'total_refutations': sum(p.refutation_count for p in self.patterns)
        }
    
    def force_interpretation_conflict(self):
        """Force a conflict between interpretations."""
        if len(self.interpretations) >= 2:
            # Select two interpretations
            interpretation_a, interpretation_b = random.sample(self.interpretations, 2)
            
            # Reduce validity of both
            interpretation_a.validity = max(0.0, interpretation_a.validity - 0.2)
            interpretation_b.validity = max(0.0, interpretation_b.validity - 0.2)
            
            # Move to questioning state
            interpretation_a.state = InterpretationState.QUESTIONING
            interpretation_b.state = InterpretationState.QUESTIONING
    
    def get_most_stable_interpretation(self) -> Optional[Interpretation]:
        """Get the most stable interpretation."""
        if not self.interpretations:
            return None
        
        return max(self.interpretations, key=lambda i: i.confidence * i.validity)
    
    def get_most_stable_pattern(self) -> Optional[Pattern]:
        """Get the most stable pattern."""
        if not self.patterns:
            return None
        
        return max(self.patterns, key=lambda p: p.confidence * p.stability)
    
    def calculate_cognitive_load(self) -> float:
        """Calculate the cognitive load based on interpretations and patterns."""
        interpretation_load = len(self.interpretations) * 0.1
        pattern_load = len(self.patterns) * 0.15
        
        # Add load from conflicting interpretations
        questioning_count = sum(1 for i in self.interpretations 
                               if i.state == InterpretationState.QUESTIONING)
        conflict_load = questioning_count * 0.2
        
        total_load = interpretation_load + pattern_load + conflict_load
        return min(1.0, total_load)
    
    def reset(self):
        """Reset the recursive failure system."""
        self.interpretations.clear()
        self.patterns.clear()
        self.failure_patterns.clear()
        self.interpretation_history.clear()
        self.interaction_positions.clear()
        self.next_interpretation_id = 0
        self.next_pattern_id = 0
