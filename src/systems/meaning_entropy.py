"""
Meaning Entropy System
Implements the gradual semantic degradation of all game elements.
Objects lose semantic clarity, interactions lose purpose clarity,
and UI elements lose functional certainty over time.
"""

import pygame
import random
import math
from typing import Dict, List, Tuple, Any
from dataclasses import dataclass
from enum import Enum


class SemanticState(Enum):
    """The semantic stability state of an element."""
    STABLE = 0
    SLIGHTLY_UNSTABLE = 1
    UNSTABLE = 2
    DEGRADED = 3
    MEANINGLESS = 4


@dataclass
class SemanticProperty:
    """A property that can degrade over time."""
    name: str
    value: Any
    clarity: float  # 1.0 = fully clear, 0.0 = completely meaningless
    original_value: Any = None
    
    def __post_init__(self):
        if self.original_value is None:
            self.original_value = self.value


class MeaningEntropySystem:
    """
    Manages the meaning entropy of all game elements.
    Every element has a hidden variable: "how stable its meaning is"
    """
    
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.semantic_drift_rate = 0.001
        self.meaning_decay_patterns = self._generate_decay_patterns()
        self.semantic_noise_threshold = 0.5
        
    def _generate_decay_patterns(self) -> List[Dict]:
        """Generate patterns for how meaning decays."""
        patterns = [
            {'type': 'gradual', 'rate': 0.01},
            {'type': 'sudden', 'threshold': 0.7, 'drop': 0.3},
            {'type': 'oscillating', 'amplitude': 0.2, 'frequency': 0.1},
            {'type': 'cascading', 'trigger': 0.5, 'cascade_rate': 0.05}
        ]
        return patterns
    
    def calculate_semantic_state(self, clarity: float) -> SemanticState:
        """Determine semantic state based on clarity level."""
        if clarity >= 0.8:
            return SemanticState.STABLE
        elif clarity >= 0.6:
            return SemanticState.SLIGHTLY_UNSTABLE
        elif clarity >= 0.4:
            return SemanticState.UNSTABLE
        elif clarity >= 0.2:
            return SemanticState.DEGRADED
        else:
            return SemanticState.MEANINGLESS
    
    def degrade_element(self, element: Dict, entropy_level: float) -> Dict:
        """
        Apply meaning entropy to a game element.
        The element's semantic properties degrade based on entropy level.
        """
        degraded = element.copy()
        
        # Apply semantic drift to element properties
        if 'semantic_clarity' not in degraded:
            degraded['semantic_clarity'] = 1.0
        
        # Reduce semantic clarity based on entropy
        clarity_loss = entropy_level * random.uniform(0.5, 1.5) * 0.01
        degraded['semantic_clarity'] = max(0.0, 
            degraded['semantic_clarity'] - clarity_loss)
        
        # Apply specific degradation based on element type
        if degraded.get('type') == 'geometric':
            degraded = self._degrade_geometric_element(degraded, entropy_level)
        elif degraded.get('type') == 'symbolic':
            degraded = self._degrade_symbolic_element(degraded, entropy_level)
        elif degraded.get('type') == 'textual':
            degraded = self._degrade_textual_element(degraded, entropy_level)
        
        # Update semantic state
        degraded['semantic_state'] = self.calculate_semantic_state(
            degraded['semantic_clarity']
        )
        
        return degraded
    
    def _degrade_geometric_element(self, element: Dict, entropy: float) -> Dict:
        """Degrade geometric elements (shapes, forms)."""
        degraded = element.copy()
        
        # Shape coherence degrades
        if 'shape_coherence' not in degraded:
            degraded['shape_coherence'] = 1.0
        
        degraded['shape_coherence'] = max(0.0, 
            degraded['shape_coherence'] - entropy * 0.02)
        
        # Edges become less defined
        if 'edge_definition' not in degraded:
            degraded['edge_definition'] = 1.0
        
        degraded['edge_definition'] = max(0.0, 
            degraded['edge_definition'] - entropy * 0.015)
        
        # Internal consistency degrades
        if 'internal_consistency' not in degraded:
            degraded['internal_consistency'] = 1.0
        
        degraded['internal_consistency'] = max(0.0, 
            degraded['internal_consistency'] - entropy * 0.01)
        
        return degraded
    
    def _degrade_symbolic_element(self, element: Dict, entropy: float) -> Dict:
        """Degrade symbolic elements (icons, representations)."""
        degraded = element.copy()
        
        # Symbolic meaning becomes ambiguous
        if 'symbolic_clarity' not in degraded:
            degraded['symbolic_clarity'] = 1.0
        
        degraded['symbolic_clarity'] = max(0.0, 
            degraded['symbolic_clarity'] - entropy * 0.025)
        
        # Reference becomes unclear
        if 'reference_stability' not in degraded:
            degraded['reference_stability'] = 1.0
        
        degraded['reference_stability'] = max(0.0, 
            degraded['reference_stability'] - entropy * 0.02)
        
        return degraded
    
    def _degrade_textual_element(self, element: Dict, entropy: float) -> Dict:
        """Degrade textual elements (words, labels)."""
        degraded = element.copy()
        
        # Text becomes less readable
        if 'text_clarity' not in degraded:
            degraded['text_clarity'] = 1.0
        
        degraded['text_clarity'] = max(0.0, 
            degraded['text_clarity'] - entropy * 0.03)
        
        # Meaning becomes ambiguous
        if 'semantic_precision' not in degraded:
            degraded['semantic_precision'] = 1.0
        
        degraded['semantic_precision'] = max(0.0, 
            degraded['semantic_precision'] - entropy * 0.025)
        
        # Apply text corruption if entropy is high
        if entropy > 0.5 and 'text' in degraded:
            degraded['text'] = self._corrupt_text(degraded['text'], entropy)
        
        return degraded
    
    def _corrupt_text(self, text: str, entropy: float) -> str:
        """Corrupt text based on entropy level."""
        if not text:
            return text
        
        corruption_rate = entropy * 0.3
        corrupted = list(text)
        
        for i in range(len(corrupted)):
            if random.random() < corruption_rate:
                # Replace with similar-looking or meaningless character
                corruption_options = [
                    corrupted[i],  # Keep original sometimes
                    '?',           # Question mark
                    '░',           # Block character
                    '▒',           # Block character
                    '▓',           # Block character
                    '█',           # Block character
                    '·',           # Middle dot
                    '…',           # Ellipsis
                    chr(random.randint(32, 126))  # Random ASCII
                ]
                corrupted[i] = random.choice(corruption_options)
        
        return ''.join(corrupted)
    
    def degrade_ui_element(self, element: Dict, entropy_level: float) -> Dict:
        """
        Apply meaning entropy to UI elements specifically.
        UI elements lose functional certainty over time.
        """
        degraded = element.copy()
        
        # Functional clarity degrades
        if 'functional_clarity' not in degraded:
            degraded['functional_clarity'] = 1.0
        
        degraded['functional_clarity'] = max(0.0, 
            degraded['functional_clarity'] - entropy_level * 0.02)
        
        # Interactive certainty degrades
        if 'interactive_certainty' not in degraded:
            degraded['interactive_certainty'] = 1.0
        
        degraded['interactive_certainty'] = max(0.0, 
            degraded['interactive_certainty'] - entropy_level * 0.025)
        
        # Purpose clarity degrades
        if 'purpose_clarity' not in degraded:
            degraded['purpose_clarity'] = 1.0
        
        degraded['purpose_clarity'] = max(0.0, 
            degraded['purpose_clarity'] - entropy_level * 0.015)
        
        # Apply text corruption if applicable
        if entropy_level > 0.4 and 'text' in degraded:
            degraded['text'] = self._corrupt_text(degraded['text'], entropy_level)
        
        return degraded
    
    def apply_semantic_noise(self, value: Any, clarity: float) -> Any:
        """
        Apply semantic noise to a value based on clarity level.
        Lower clarity = more noise in the meaning.
        """
        if clarity >= 0.9:
            return value
        
        noise_intensity = (1.0 - clarity) * 0.5
        
        if isinstance(value, (int, float)):
            # Add numerical noise
            noise = random.uniform(-noise_intensity, noise_intensity)
            if isinstance(value, int):
                return int(value + noise * value)
            return value + noise * value
        
        elif isinstance(value, str):
            # Add semantic noise to text
            if random.random() < noise_intensity:
                return self._corrupt_text(value, noise_intensity)
            return value
        
        elif isinstance(value, (tuple, list)):
            # Apply noise to each element
            noisy = []
            for item in value:
                noisy.append(self.apply_semantic_noise(item, clarity))
            return type(value)(noisy)
        
        return value
    
    def get_semantic_drift(self, base_value: float, entropy: float) -> float:
        """
        Calculate semantic drift from a base value.
        Values drift away from their original meaning over time.
        """
        drift_amount = entropy * random.uniform(0.5, 1.5)
        return base_value + (random.random() - 0.5) * drift_amount
    
    def check_meaning_collapse(self, element: Dict) -> bool:
        """
        Check if an element has undergone meaning collapse.
        Meaning collapse occurs when semantic clarity drops too low.
        """
        clarity = element.get('semantic_clarity', 1.0)
        return clarity < 0.1
    
    def restore_partial_meaning(self, element: Dict, amount: float = 0.1) -> Dict:
        """
        Attempt to restore partial meaning to an element.
        This is rarely successful and represents the player's
        attempt to re-establish understanding.
        """
        restored = element.copy()
        
        if 'semantic_clarity' in restored:
            # Restoration is not guaranteed
            if random.random() > 0.5:
                restored['semantic_clarity'] = min(1.0, 
                    restored['semantic_clarity'] + amount)
            else:
                # Failed restoration attempt - actually decreases clarity
                restored['semantic_clarity'] = max(0.0, 
                    restored['semantic_clarity'] - amount * 0.5)
        
        return restored
    
    def generate_meaning_fragment(self, original: Any, entropy: float) -> Any:
        """
        Generate a fragment of meaning from an original value.
        Represents partial understanding when full comprehension fails.
        """
        if isinstance(original, str):
            # Return a fragment of the text
            if len(original) > 3:
                fragment_length = max(1, int(len(original) * (1 - entropy)))
                start_pos = random.randint(0, len(original) - fragment_length)
                return original[start_pos:start_pos + fragment_length]
            return original
        
        elif isinstance(original, (int, float)):
            # Return an approximation
            approximation = original * random.uniform(0.8, 1.2)
            if isinstance(original, int):
                return int(approximation)
            return approximation
        
        elif isinstance(original, (tuple, list)):
            # Return a subset
            if len(original) > 1:
                subset_length = max(1, int(len(original) * (1 - entropy)))
                return type(original)(original[:subset_length])
            return original
        
        return original
