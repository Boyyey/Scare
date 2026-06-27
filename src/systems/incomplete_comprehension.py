"""
Incomplete Comprehension System
Implements the core mechanic where everything the player interacts with is almost understandable.
UI shows partial information that never fully resolves, symbols appear but never form a complete system,
patterns repeat but never perfectly. This creates perceptual closure without resolution.
"""

import pygame
import random
import math
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from enum import Enum

from src.types import CognitivePhase


class ComprehensionLevel(Enum):
    """Levels of comprehension available to the player."""
    FULL = 0           # Complete understanding
    PARTIAL = 1        # Partial understanding
    FRAGMENTED = 2     # Fragmented understanding
    GESTALT = 3        # Only general sense
    IMPRESSION = 4     # Vague impression
    NONE = 5           # No comprehension


@dataclass
class PartialInformation:
    """A piece of information that is never fully complete."""
    content: str
    completeness: float  # 0.0 to 1.0
    confidence: float    # How confident the system is in this information
    stability: float     # How stable this information is over time


@dataclass
class UnresolvedSymbol:
    """A symbol that appears but never fully resolves into meaning."""
    base_form: str
    current_form: str
    resolution_progress: float  # 0.0 to 1.0, never reaches 1.0
    ambiguity: float


class IncompleteComprehensionSystem:
    """
    Manages the incomplete comprehension of all game elements.
    The brain keeps trying to "complete" meaning but fails.
    """
    
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.partial_informations: List[PartialInformation] = []
        self.unresolved_symbols: List[UnresolvedSymbol] = []
        
        # Generate initial partial information
        self._generate_initial_partial_info()
        
        # Generate initial unresolved symbols
        self._generate_initial_symbols()
        
        # Pattern repetition (never perfect)
        self.pattern_history: List[Dict] = []
        self.max_pattern_history = 20
        
        # Font setup
        self.font_sizes = [12, 14, 16, 18, 20]
        self.current_font_size = 14
        
    def _generate_initial_partial_info(self):
        """Generate initial partial information pieces."""
        info_templates = [
            "The structure is {adjective} but {condition}",
            "Understanding {verb} when {condition}",
            "The {noun} appears to {verb}",
            "Meaning {verb} from {source}",
            "Reality {adverb} {verb}",
            "Perception {verb} {adjective}",
            "The pattern {verb} {adverb}",
            "{noun} cannot be {verb}",
            "Understanding {verb} incomplete",
            "The {noun} {verb} {adjective}"
        ]
        
        adjectives = ["unstable", "shifting", "incomplete", "uncertain", "ambiguous", "fading"]
        verbs = ["drifts", "shifts", "changes", "fades", "dissolves", "emerges"]
        conditions = ["observed", "ignored", "questioned", "accepted", "rejected", "pursued"]
        nouns = ["structure", "pattern", "meaning", "reality", "perception", "understanding"]
        adverbs = ["slowly", "gradually", "suddenly", "constantly", "inevitably", "relentlessly"]
        sources = ["within", "without", "beyond", "beneath", "above", "between"]
        
        for _ in range(10):
            template = random.choice(info_templates)
            info = template.format(
                adjective=random.choice(adjectives),
                verb=random.choice(verbs),
                condition=random.choice(conditions),
                noun=random.choice(nouns),
                adverb=random.choice(adverbs),
                source=random.choice(sources)
            )
            
            partial_info = PartialInformation(
                content=info,
                completeness=random.uniform(0.3, 0.7),
                confidence=random.uniform(0.4, 0.8),
                stability=random.uniform(0.5, 0.9)
            )
            self.partial_informations.append(partial_info)
    
    def _generate_initial_symbols(self):
        """Generate initial unresolved symbols."""
        symbol_forms = [
            "○", "□", "△", "◇", "☆", "◈", "◉", "◎", "⊙", "⊕",
            "∞", "∅", "∈", "∉", "∋", "∏", "∑", "∫", "∂", "∇",
            "≈", "≠", "≤", "≥", "≡", "±", "∓", "×", "÷", "√"
        ]
        
        for _ in range(15):
            base = random.choice(symbol_forms)
            symbol = UnresolvedSymbol(
                base_form=base,
                current_form=base,
                resolution_progress=random.uniform(0.1, 0.7),
                ambiguity=random.uniform(0.3, 0.8)
            )
            self.unresolved_symbols.append(symbol)
    
    def get_comprehension_level(self, degradation: float) -> ComprehensionLevel:
        """Determine comprehension level based on degradation."""
        if degradation < 0.2:
            return ComprehensionLevel.FULL
        elif degradation < 0.4:
            return ComprehensionLevel.PARTIAL
        elif degradation < 0.6:
            return ComprehensionLevel.FRAGMENTED
        elif degradation < 0.8:
            return ComprehensionLevel.GESTALT
        elif degradation < 0.95:
            return ComprehensionLevel.IMPRESSION
        else:
            return ComprehensionLevel.NONE
    
    def generate_ui_elements(self, phase: 'CognitivePhase', degradation: float) -> List[Dict]:
        """Generate UI elements based on cognitive phase and degradation."""
        elements = []
        
        comprehension = self.get_comprehension_level(degradation)
        
        # Generate different UI elements based on phase
        if phase == CognitivePhase.COHERENCE:
            elements.extend(self._generate_coherence_ui(comprehension))
        elif phase == CognitivePhase.DOUBT:
            elements.extend(self._generate_doubt_ui(comprehension))
        elif phase == CognitivePhase.COGNITIVE_STRAIN:
            elements.extend(self._generate_strain_ui(comprehension))
        elif phase == CognitivePhase.DISSOLUTION:
            elements.extend(self._generate_dissolution_ui(comprehension))
        
        return elements
    
    def _generate_coherence_ui(self, comprehension: ComprehensionLevel) -> List[Dict]:
        """Generate UI elements for coherence phase."""
        elements = []
        
        # Partial information display
        for i, info in enumerate(self.partial_informations[:3]):
            element = {
                'type': 'text',
                'text': self._truncate_to_comprehension(info.content, comprehension),
                'position': (50, 50 + i * 30),
                'font_size': 14,
                'color': (150, 150, 160),
                'alpha': int(info.confidence * 200)
            }
            elements.append(element)
        
        # Unresolved symbols
        for i, symbol in enumerate(self.unresolved_symbols[:5]):
            element = {
                'type': 'symbol',
                'symbol': self._degrade_symbol(symbol.current_form, comprehension),
                'position': (self.screen.get_width() - 100, 50 + i * 30),
                'font_size': 20,
                'color': (120, 120, 140),
                'alpha': int((1 - symbol.ambiguity) * 180)
            }
            elements.append(element)
        
        return elements
    
    def _generate_doubt_ui(self, comprehension: ComprehensionLevel) -> List[Dict]:
        """Generate UI elements for doubt phase."""
        elements = []
        
        # More partial information, less complete
        for i, info in enumerate(self.partial_informations[:5]):
            element = {
                'type': 'text',
                'text': self._truncate_to_comprehension(info.content, comprehension),
                'position': (50, 50 + i * 30),
                'font_size': 14,
                'color': (130, 130, 150),
                'alpha': int(info.confidence * 150)
            }
            elements.append(element)
        
        # More symbols, more ambiguous
        for i, symbol in enumerate(self.unresolved_symbols[:8]):
            element = {
                'type': 'symbol',
                'symbol': self._degrade_symbol(symbol.current_form, comprehension),
                'position': (self.screen.get_width() - 100, 50 + i * 30),
                'font_size': 20,
                'color': (110, 110, 130),
                'alpha': int((1 - symbol.ambiguity) * 150)
            }
            elements.append(element)
        
        # Add incomplete patterns
        elements.append(self._generate_incomplete_pattern(100, 200, comprehension))
        
        return elements
    
    def _generate_strain_ui(self, comprehension: ComprehensionLevel) -> List[Dict]:
        """Generate UI elements for cognitive strain phase."""
        elements = []
        
        # Fragmented information
        for i, info in enumerate(self.partial_informations[:4]):
            element = {
                'type': 'text',
                'text': self._truncate_to_comprehension(info.content, comprehension),
                'position': (50, 50 + i * 35),
                'font_size': 14,
                'color': (100, 100, 120),
                'alpha': int(info.confidence * 100)
            }
            elements.append(element)
        
        # Highly ambiguous symbols
        for i, symbol in enumerate(self.unresolved_symbols[:10]):
            element = {
                'type': 'symbol',
                'symbol': self._degrade_symbol(symbol.current_form, comprehension),
                'position': (self.screen.get_width() - 100, 50 + i * 30),
                'font_size': 18,
                'color': (90, 90, 110),
                'alpha': int((1 - symbol.ambiguity) * 120)
            }
            elements.append(element)
        
        # Multiple incomplete patterns
        elements.append(self._generate_incomplete_pattern(100, 250, comprehension))
        elements.append(self._generate_incomplete_pattern(300, 250, comprehension))
        
        return elements
    
    def _generate_dissolution_ui(self, comprehension: ComprehensionLevel) -> List[Dict]:
        """Generate UI elements for dissolution phase."""
        elements = []
        
        # Only vague impressions remain
        if comprehension != ComprehensionLevel.NONE:
            for i, info in enumerate(self.partial_informations[:2]):
                element = {
                    'type': 'text',
                    'text': self._truncate_to_comprehension(info.content, comprehension),
                    'position': (50, 50 + i * 40),
                    'font_size': 14,
                    'color': (70, 70, 90),
                    'alpha': int(info.confidence * 50)
                }
                elements.append(element)
        
        # Almost meaningless symbols
        for i, symbol in enumerate(self.unresolved_symbols[:12]):
            element = {
                'type': 'symbol',
                'symbol': self._degrade_symbol(symbol.current_form, comprehension),
                'position': (self.screen.get_width() - 100, 50 + i * 30),
                'font_size': 16,
                'color': (60, 60, 80),
                'alpha': int((1 - symbol.ambiguity) * 80)
            }
            elements.append(element)
        
        # Dissolving patterns
        elements.append(self._generate_incomplete_pattern(150, 300, comprehension))
        elements.append(self._generate_incomplete_pattern(350, 300, comprehension))
        elements.append(self._generate_incomplete_pattern(550, 300, comprehension))
        
        return elements
    
    def _truncate_to_comprehension(self, text: str, comprehension: ComprehensionLevel) -> str:
        """Truncate text based on comprehension level."""
        if comprehension == ComprehensionLevel.FULL:
            return text
        elif comprehension == ComprehensionLevel.PARTIAL:
            # Show most of the text
            if len(text) > 20:
                return text[:20] + "..."
            return text
        elif comprehension == ComprehensionLevel.FRAGMENTED:
            # Show fragments
            words = text.split()
            if len(words) > 2:
                return " ".join(words[:2]) + "..."
            return text[:10] + "..."
        elif comprehension == ComprehensionLevel.GESTALT:
            # Only first word
            words = text.split()
            if words:
                return words[0][:8] + "..."
            return "..."
        elif comprehension == ComprehensionLevel.IMPRESSION:
            # Just a few characters
            return text[:5] + "..."
        else:
            return "..."
    
    def _degrade_symbol(self, symbol: str, comprehension: ComprehensionLevel) -> str:
        """Degrade a symbol based on comprehension level."""
        if comprehension == ComprehensionLevel.FULL:
            return symbol
        elif comprehension == ComprehensionLevel.PARTIAL:
            # Slight modification
            if random.random() < 0.3:
                return "?" + symbol[1:]
            return symbol
        elif comprehension == ComprehensionLevel.FRAGMENTED:
            # More degradation
            if random.random() < 0.5:
                return "░"
            return symbol
        elif comprehension == ComprehensionLevel.GESTALT:
            # Mostly degraded
            if random.random() < 0.7:
                return "▒"
            return symbol
        elif comprehension == ComprehensionLevel.IMPRESSION:
            # Heavily degraded
            return "▓"
        else:
            return "█"
    
    def _generate_incomplete_pattern(self, x: int, y: int, comprehension: ComprehensionLevel) -> Dict:
        """Generate an incomplete pattern that never resolves."""
        pattern_types = ['circular', 'linear', 'radial', 'spiral']
        pattern_type = random.choice(pattern_types)
        
        completeness = {
            ComprehensionLevel.FULL: 0.9,
            ComprehensionLevel.PARTIAL: 0.7,
            ComprehensionLevel.FRAGMENTED: 0.5,
            ComprehensionLevel.GESTALT: 0.3,
            ComprehensionLevel.IMPRESSION: 0.15,
            ComprehensionLevel.NONE: 0.05
        }.get(comprehension, 0.5)
        
        return {
            'type': 'pattern',
            'pattern_type': pattern_type,
            'position': (x, y),
            'completeness': completeness,
            'color': (100, 100, 120),
            'alpha': 100
        }
    
    def render_ui_element(self, surface: pygame.Surface, element: Dict, anchor_stability: float):
        """Render a UI element with anchor degradation applied."""
        # Apply anchor stability to position
        pos_x = element['position'][0]
        pos_y = element['position'][1]
        
        if anchor_stability < 1.0:
            pos_x += random.uniform(-5, 5) * (1 - anchor_stability)
            pos_y += random.uniform(-5, 5) * (1 - anchor_stability)
        
        # Apply anchor stability to alpha
        alpha = element.get('alpha', 255)
        alpha = int(alpha * anchor_stability)
        
        if element['type'] == 'text':
            self._render_text(surface, element['text'], (pos_x, pos_y), 
                            element['font_size'], element['color'], alpha)
        elif element['type'] == 'symbol':
            self._render_text(surface, element['symbol'], (pos_x, pos_y),
                            element['font_size'], element['color'], alpha)
        elif element['type'] == 'pattern':
            self._render_pattern(surface, element, (pos_x, pos_y), alpha)
    
    def _render_text(self, surface: pygame.Surface, text: str, position: Tuple[float, float],
                     font_size: int, color: Tuple[int, int, int], alpha: int):
        """Render text with alpha blending."""
        try:
            font = pygame.font.Font(None, font_size * 2)
            text_surface = font.render(text, True, color)
            text_surface.set_alpha(alpha)
            surface.blit(text_surface, position)
        except:
            pass
    
    def _render_pattern(self, surface: pygame.Surface, element: Dict, position: Tuple[float, float], alpha: int):
        """Render an incomplete pattern."""
        pattern_type = element['pattern_type']
        completeness = element['completeness']
        color = element['color']
        
        pattern_surface = pygame.Surface((100, 100), pygame.SRCALPHA)
        pattern_color = (*color, alpha)
        
        if pattern_type == 'circular':
            # Incomplete circle
            rect = pygame.Rect(10, 10, 80, 80)
            start_angle = 0
            end_angle = math.pi * 2 * completeness
            pygame.draw.arc(pattern_surface, pattern_color, rect, start_angle, end_angle, 2)
        
        elif pattern_type == 'linear':
            # Incomplete line
            end_x = 10 + 80 * completeness
            pygame.draw.line(pattern_surface, pattern_color, (10, 50), (end_x, 50), 2)
        
        elif pattern_type == 'radial':
            # Incomplete radial pattern
            center = (50, 50)
            num_lines = int(8 * completeness)
            for i in range(num_lines):
                angle = (i / 8) * math.pi * 2
                end_x = center[0] + math.cos(angle) * 40
                end_y = center[1] + math.sin(angle) * 40
                pygame.draw.line(pattern_surface, pattern_color, center, (end_x, end_y), 1)
        
        elif pattern_type == 'spiral':
            # Incomplete spiral
            center = (50, 50)
            points = []
            max_angle = math.pi * 4 * completeness
            for angle in [i * 0.1 for i in range(int(max_angle * 10))]:
                radius = angle * 3
                x = center[0] + math.cos(angle) * radius
                y = center[1] + math.sin(angle) * radius
                if 0 <= x <= 100 and 0 <= y <= 100:
                    points.append((x, y))
            
            if len(points) > 1:
                pygame.draw.lines(pattern_surface, pattern_color, False, points, 1)
        
        surface.blit(pattern_surface, position)
    
    def render_element(self, surface: pygame.Surface, element: Dict, position: Tuple[float, float],
                      degradation: float):
        """Render a game element with incomplete comprehension."""
        element_type = element.get('type', 'unknown')
        comprehension = self.get_comprehension_level(degradation)
        
        if element_type == 'geometric':
            self._render_geometric_element(surface, element, position, comprehension)
        elif element_type == 'symbolic':
            self._render_symbolic_element(surface, element, position, comprehension)
        elif element_type == 'textual':
            self._render_textual_element(surface, element, position, comprehension)
    
    def _render_geometric_element(self, surface: pygame.Surface, element: Dict, position: Tuple[float, float],
                                  comprehension: ComprehensionLevel):
        """Render a geometric element with incomplete comprehension."""
        shape = element.get('shape', 'circle')
        size = element.get('size', 30)
        color = element.get('color', (100, 100, 120))
        
        # Apply shape coherence degradation
        shape_coherence = element.get('shape_coherence', 1.0)
        edge_definition = element.get('edge_definition', 1.0)
        
        # Adjust rendering based on comprehension
        alpha = int(255 * shape_coherence * edge_definition)
        render_color = (*color, alpha)
        
        if comprehension == ComprehensionLevel.NONE:
            # Almost invisible
            alpha = 30
            render_color = (*color, alpha)
        
        element_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
        
        if shape == 'circle':
            if comprehension == ComprehensionLevel.FULL:
                pygame.draw.circle(element_surface, render_color, (size, size), size)
            else:
                # Incomplete circle
                rect = pygame.Rect(0, 0, size * 2, size * 2)
                start_angle = 0
                end_angle = math.pi * 2 * shape_coherence
                pygame.draw.arc(element_surface, render_color, rect, start_angle, end_angle, 2)
        
        elif shape == 'square':
            if comprehension == ComprehensionLevel.FULL:
                pygame.draw.rect(element_surface, render_color, (0, 0, size * 2, size * 2))
            else:
                # Incomplete square
                line_length = size * 2 * shape_coherence
                pygame.draw.line(element_surface, render_color, (0, 0), (line_length, 0), 2)
                if shape_coherence > 0.5:
                    pygame.draw.line(element_surface, render_color, (line_length, 0), (line_length, size * 2), 2)
        
        elif shape == 'triangle':
            if comprehension == ComprehensionLevel.FULL:
                points = [(size, 0), (0, size * 2), (size * 2, size * 2)]
                pygame.draw.polygon(element_surface, render_color, points)
            else:
                # Incomplete triangle
                points = [(size, 0), (0, size * 2), (size * 2, size * 2)]
                if shape_coherence > 0.3:
                    pygame.draw.line(element_surface, render_color, points[0], points[1], 2)
                if shape_coherence > 0.6:
                    pygame.draw.line(element_surface, render_color, points[1], points[2], 2)
        
        surface.blit(element_surface, (position[0] - size, position[1] - size))
    
    def _render_symbolic_element(self, surface: pygame.Surface, element: Dict, position: Tuple[float, float],
                                   comprehension: ComprehensionLevel):
        """Render a symbolic element with incomplete comprehension."""
        symbol = element.get('symbol', '?')
        size = element.get('size', 24)
        color = element.get('color', (100, 100, 120))
        
        symbolic_clarity = element.get('symbolic_clarity', 1.0)
        
        degraded_symbol = self._degrade_symbol(symbol, comprehension)
        
        alpha = int(255 * symbolic_clarity)
        render_color = (*color, alpha)
        
        self._render_text(surface, degraded_symbol, position, size, render_color, alpha)
    
    def _render_textual_element(self, surface: pygame.Surface, element: Dict, position: Tuple[float, float],
                                 comprehension: ComprehensionLevel):
        """Render a textual element with incomplete comprehension."""
        text = element.get('text', '')
        size = element.get('size', 14)
        color = element.get('color', (100, 100, 120))
        
        text_clarity = element.get('text_clarity', 1.0)
        
        truncated_text = self._truncate_to_comprehension(text, comprehension)
        
        alpha = int(255 * text_clarity)
        render_color = (*color, alpha)
        
        self._render_text(surface, truncated_text, position, size, render_color, alpha)
    
    def update_symbols(self, degradation: float):
        """Update unresolved symbols to prevent resolution."""
        for symbol in self.unresolved_symbols:
            # Symbols never fully resolve
            if symbol.resolution_progress > 0.8:
                symbol.resolution_progress = random.uniform(0.3, 0.7)
            
            # Slowly progress toward resolution (but never reach it)
            symbol.resolution_progress += random.uniform(0, 0.01)
            symbol.resolution_progress = min(0.85, symbol.resolution_progress)
            
            # Increase ambiguity with degradation
            symbol.ambiguity = min(1.0, symbol.ambiguity + degradation * 0.001)
    
    def update_partial_info(self, degradation: float):
        """Update partial information to maintain incompleteness."""
        for info in self.partial_informations:
            # Information never becomes complete
            if info.completeness > 0.8:
                info.completeness = random.uniform(0.4, 0.7)
            
            # Slowly increase completeness (but never reach it)
            info.completeness += random.uniform(0, 0.005)
            info.completeness = min(0.75, info.completeness)
            
            # Decrease confidence with degradation
            info.confidence = max(0.2, info.confidence - degradation * 0.0005)
            
            # Decrease stability with degradation
            info.stability = max(0.3, info.stability - degradation * 0.0003)
