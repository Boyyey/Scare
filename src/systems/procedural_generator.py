"""
Procedural Generation System
Implements infinite procedural content generation for the game.
Generates elements that evolve and mutate based on entropy levels,
ensuring the game never repeats and always presents new forms of disorientation.
"""

import pygame
import random
import math
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, field
from enum import Enum


class ElementType(Enum):
    """Types of procedurally generated elements."""
    GEOMETRIC = 0
    SYMBOLIC = 1
    TEXTUAL = 2
    ABSTRACT = 3
    STRUCTURAL = 4
    TRANSITIONAL = 5


@dataclass
class ProceduralElement:
    """A procedurally generated game element."""
    id: int
    element_type: ElementType
    position: Tuple[float, float]
    properties: Dict
    generation_seed: float
    mutation_count: int = 0
    complexity: float = 0.5
    
    def mutate(self, mutation_strength: float) -> 'ProceduralElement':
        """Create a mutated version of this element."""
        mutated = ProceduralElement(
            id=self.id,
            element_type=self.element_type,
            position=self.position,
            properties=self.properties.copy(),
            generation_seed=self.generation_seed + mutation_strength,
            mutation_count=self.mutation_count + 1,
            complexity=min(1.0, self.complexity + mutation_strength * 0.1)
        )
        
        # Mutate properties
        for key in mutated.properties:
            if isinstance(mutated.properties[key], (int, float)):
                value = mutated.properties[key]
                change = random.uniform(-mutation_strength, mutation_strength) * value
                mutated.properties[key] = value + change
        
        return mutated


class ProceduralGenerator:
    """
    Generates infinite procedural content that evolves based on entropy.
    Ensures the game never repeats and always presents new forms of disorientation.
    """
    
    def __init__(self):
        self.next_element_id = 0
        self.generation_seeds: List[float] = []
        self.element_templates = self._generate_element_templates()
        self.mutation_history: List[Dict] = []
        self.max_history = 200
        
        # Generation parameters
        self.base_complexity = 0.3
        self.complexity_growth_rate = 0.05
        self.max_complexity = 0.9
        
        # Seed management
        self.current_seed = random.random()
        self.seed_evolution_rate = 0.01
        
    def _generate_element_templates(self) -> List[Dict]:
        """Generate base templates for different element types."""
        templates = []
        
        # Geometric templates
        geometric_shapes = ['circle', 'square', 'triangle', 'pentagon', 'hexagon', 'octagon']
        for shape in geometric_shapes:
            templates.append({
                'type': 'geometric',
                'shape': shape,
                'size': random.uniform(20, 60),
                'rotation': random.uniform(0, 360),
                'color': self._generate_color(),
                'edge_count': self._get_edge_count(shape)
            })
        
        # Symbolic templates
        symbols = ['○', '□', '△', '◇', '☆', '◈', '◉', '◎', '⊙', '⊕', '∞', '∅', '∈', '∉']
        for symbol in symbols:
            templates.append({
                'type': 'symbolic',
                'symbol': symbol,
                'size': random.uniform(16, 32),
                'color': self._generate_color(),
                'variation': random.uniform(0, 1)
            })
        
        # Textual templates
        textual_templates = [
            "structure", "pattern", "meaning", "reality", "perception",
            "understanding", "entropy", "dissolution", "emergence", "transition"
        ]
        for text in textual_templates:
            templates.append({
                'type': 'textual',
                'text': text,
                'size': random.uniform(12, 20),
                'color': self._generate_color(),
                'fragmentation': random.uniform(0, 0.3)
            })
        
        # Abstract templates
        abstract_types = ['wave', 'spiral', 'fractal', 'noise', 'gradient']
        for abstract_type in abstract_types:
            templates.append({
                'type': 'abstract',
                'abstract_type': abstract_type,
                'complexity': random.uniform(0.3, 0.7),
                'color': self._generate_color(),
                'parameters': self._generate_abstract_parameters(abstract_type)
            })
        
        return templates
    
    def _generate_color(self) -> Tuple[int, int, int]:
        """Generate a muted, atmospheric color."""
        # Use a limited palette for consistency
        base_values = [20, 30, 40, 50, 60, 70, 80]
        r = random.choice(base_values) + random.randint(-10, 10)
        g = random.choice(base_values) + random.randint(-10, 10)
        b = random.choice(base_values) + random.randint(-10, 10)
        return (max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b)))
    
    def _get_edge_count(self, shape: str) -> int:
        """Get the number of edges for a shape."""
        edge_counts = {
            'circle': 0,
            'square': 4,
            'triangle': 3,
            'pentagon': 5,
            'hexagon': 6,
            'octagon': 8
        }
        return edge_counts.get(shape, 4)
    
    def _generate_abstract_parameters(self, abstract_type: str) -> Dict:
        """Generate parameters for abstract elements."""
        parameters = {}
        
        if abstract_type == 'wave':
            parameters = {
                'frequency': random.uniform(0.5, 2.0),
                'amplitude': random.uniform(10, 30),
                'phase': random.uniform(0, math.pi * 2)
            }
        elif abstract_type == 'spiral':
            parameters = {
                'tightness': random.uniform(0.1, 0.5),
                'rotations': random.uniform(1, 3),
                'direction': random.choice([-1, 1])
            }
        elif abstract_type == 'fractal':
            parameters = {
                'depth': random.randint(2, 4),
                'scale': random.uniform(0.5, 0.8),
                'branches': random.randint(2, 4)
            }
        elif abstract_type == 'noise':
            parameters = {
                'density': random.uniform(0.3, 0.7),
                'scale': random.uniform(1, 5),
                'octaves': random.randint(1, 3)
            }
        elif abstract_type == 'gradient':
            parameters = {
                'direction': random.uniform(0, 360),
                'stops': random.randint(2, 4)
            }
        
        return parameters
    
    def generate_initial_elements(self, count: int) -> List[Dict]:
        """Generate initial procedural elements."""
        elements = []
        
        for _ in range(count):
            element = self.generate_single_element(0.0)
            elements.append(element)
        
        return elements
    
    def generate_single_element(self, entropy_level: float) -> Dict:
        """Generate a single procedural element based on entropy level."""
        # Select template based on entropy
        template = self._select_template(entropy_level)
        
        # Generate position
        position = self._generate_position(entropy_level)
        
        # Apply entropy-based modifications
        element = self._apply_entropy_modifications(template, entropy_level)
        
        # Add procedural metadata
        element['id'] = self.next_element_id
        element['position'] = position
        element['generation_seed'] = self.current_seed
        element['complexity'] = self.base_complexity + entropy_level * self.complexity_growth_rate
        element['complexity'] = min(self.max_complexity, element['complexity'])
        
        self.next_element_id += 1
        
        # Evolve seed
        self.current_seed = (self.current_seed + self.seed_evolution_rate) % 1.0
        
        return element
    
    def _select_template(self, entropy_level: float) -> Dict:
        """Select a template based on entropy level."""
        # Higher entropy = more abstract and complex elements
        if entropy_level < 0.3:
            # Prefer simple geometric and symbolic elements
            simple_templates = [t for t in self.element_templates 
                              if t['type'] in ['geometric', 'symbolic']]
            return random.choice(simple_templates)
        elif entropy_level < 0.6:
            # Mix of all types
            return random.choice(self.element_templates)
        else:
            # Prefer abstract and complex elements
            complex_templates = [t for t in self.element_templates 
                               if t['type'] in ['abstract', 'structural']]
            if complex_templates:
                return random.choice(complex_templates)
            return random.choice(self.element_templates)
    
    def _generate_position(self, entropy_level: float) -> Tuple[float, float]:
        """Generate a position based on entropy level."""
        # Higher entropy = more scattered positions
        if entropy_level < 0.3:
            # More clustered positions
            center_x = random.uniform(200, 1080)
            center_y = random.uniform(150, 570)
            offset = random.uniform(0, 100)
            return (center_x + random.uniform(-offset, offset),
                   center_y + random.uniform(-offset, offset))
        else:
            # More scattered positions
            return (random.uniform(50, 1230),
                   random.uniform(50, 670))
    
    def _apply_entropy_modifications(self, template: Dict, entropy_level: float) -> Dict:
        """Apply entropy-based modifications to a template."""
        element = template.copy()
        
        # Modify size based on entropy
        if 'size' in element:
            size_variation = entropy_level * 0.5
            element['size'] = element['size'] * (1 + random.uniform(-size_variation, size_variation))
        
        # Modify color based on entropy
        if 'color' in element:
            color_shift = int(entropy_level * 30)
            element['color'] = (
                max(0, min(255, element['color'][0] + random.randint(-color_shift, color_shift))),
                max(0, min(255, element['color'][1] + random.randint(-color_shift, color_shift))),
                max(0, min(255, element['color'][2] + random.randint(-color_shift, color_shift)))
            )
        
        # Add entropy-based properties
        element['entropy_affected'] = True
        element['entropy_level'] = entropy_level
        
        return element
    
    def mutate_element(self, element: Dict, entropy_level: float) -> Dict:
        """Mutate an existing element based on entropy level."""
        mutated = element.copy()
        
        # Increase mutation count
        mutated['mutation_count'] = mutated.get('mutation_count', 0) + 1
        
        # Mutate position
        position_drift = entropy_level * 50
        mutated['position'] = (
            mutated['position'][0] + random.uniform(-position_drift, position_drift),
            mutated['position'][1] + random.uniform(-position_drift, position_drift)
        )
        
        # Mutate properties
        if 'size' in mutated:
            size_change = random.uniform(0.8, 1.2)
            mutated['size'] = mutated['size'] * size_change
        
        if 'color' in mutated:
            color_drift = int(entropy_level * 20)
            mutated['color'] = (
                max(0, min(255, mutated['color'][0] + random.randint(-color_drift, color_drift))),
                max(0, min(255, mutated['color'][1] + random.randint(-color_drift, color_drift))),
                max(0, min(255, mutated['color'][2] + random.randint(-color_drift, color_drift)))
            )
        
        # Mutate complexity
        mutated['complexity'] = min(1.0, 
            mutated.get('complexity', 0.5) + entropy_level * 0.05)
        
        # Record mutation
        self.mutation_history.append({
            'element_id': mutated['id'],
            'mutation_count': mutated['mutation_count'],
            'entropy_level': entropy_level,
            'time': pygame.time.get_ticks() / 1000.0
        })
        
        if len(self.mutation_history) > self.max_history:
            self.mutation_history.pop(0)
        
        return mutated
    
    def generate_transitional_element(self, element_a: Dict, element_b: Dict, 
                                    transition_factor: float) -> Dict:
        """Generate a transitional element between two elements."""
        transitional = {
            'id': self.next_element_id,
            'type': 'transitional',
            'source_a': element_a['id'],
            'source_b': element_b['id'],
            'transition_factor': transition_factor
        }
        
        # Interpolate positions
        transitional['position'] = (
            element_a['position'][0] * (1 - transition_factor) + 
            element_b['position'][0] * transition_factor,
            element_a['position'][1] * (1 - transition_factor) + 
            element_b['position'][1] * transition_factor
        )
        
        # Interpolate sizes if both have size
        if 'size' in element_a and 'size' in element_b:
            transitional['size'] = (element_a['size'] * (1 - transition_factor) + 
                                   element_b['size'] * transition_factor)
        
        # Interpolate colors if both have color
        if 'color' in element_a and 'color' in element_b:
            transitional['color'] = (
                int(element_a['color'][0] * (1 - transition_factor) + 
                    element_b['color'][0] * transition_factor),
                int(element_a['color'][1] * (1 - transition_factor) + 
                    element_b['color'][1] * transition_factor),
                int(element_a['color'][2] * (1 - transition_factor) + 
                    element_b['color'][2] * transition_factor)
            )
        
        # Set complexity
        transitional['complexity'] = max(
            element_a.get('complexity', 0.5),
            element_b.get('complexity', 0.5)
        )
        
        self.next_element_id += 1
        
        return transitional
    
    def generate_cluster(self, center: Tuple[float, float], count: int, 
                        entropy_level: float, spread: float = 100) -> List[Dict]:
        """Generate a cluster of related elements."""
        cluster = []
        
        # Generate base element for the cluster
        base_element = self.generate_single_element(entropy_level)
        base_element['position'] = center
        
        for i in range(count):
            # Create variation of base element
            element = base_element.copy()
            element['id'] = self.next_element_id
            
            # Offset position
            angle = (i / count) * math.pi * 2
            distance = random.uniform(0, spread)
            element['position'] = (
                center[0] + math.cos(angle) * distance,
                center[1] + math.sin(angle) * distance
            )
            
            # Mutate properties slightly
            if 'size' in element:
                element['size'] = element['size'] * random.uniform(0.8, 1.2)
            
            if 'color' in element:
                color_shift = int(entropy_level * 15)
                element['color'] = (
                    max(0, min(255, element['color'][0] + random.randint(-color_shift, color_shift))),
                    max(0, min(255, element['color'][1] + random.randint(-color_shift, color_shift))),
                    max(0, min(255, element['color'][2] + random.randint(-color_shift, color_shift)))
                )
            
            self.next_element_id += 1
            cluster.append(element)
        
        return cluster
    
    def generate_sequence(self, start_pos: Tuple[float, float], end_pos: Tuple[float, float],
                        count: int, entropy_level: float) -> List[Dict]:
        """Generate a sequence of elements between two positions."""
        sequence = []
        
        for i in range(count):
            t = i / (count - 1) if count > 1 else 0
            
            # Interpolate position
            position = (
                start_pos[0] * (1 - t) + end_pos[0] * t,
                start_pos[1] * (1 - t) + end_pos[1] * t
            )
            
            # Generate element at this position
            element = self.generate_single_element(entropy_level)
            element['position'] = position
            
            # Add sequence metadata
            element['sequence_index'] = i
            element['sequence_progress'] = t
            
            sequence.append(element)
        
        return sequence
    
    def evolve_generation_parameters(self, entropy_level: float):
        """Evolve generation parameters based on entropy level."""
        # Increase base complexity with entropy
        self.base_complexity = min(self.max_complexity,
            self.base_complexity + entropy_level * 0.01)
        
        # Increase complexity growth rate with entropy
        self.complexity_growth_rate = min(0.1,
            self.complexity_growth_rate + entropy_level * 0.001)
        
        # Evolve seed faster with higher entropy
        self.seed_evolution_rate = min(0.05,
            self.seed_evolution_rate + entropy_level * 0.0005)
    
    def get_generation_statistics(self) -> Dict:
        """Get statistics about procedural generation."""
        return {
            'total_elements_generated': self.next_element_id,
            'current_seed': self.current_seed,
            'base_complexity': self.base_complexity,
            'complexity_growth_rate': self.complexity_growth_rate,
            'total_mutations': len(self.mutation_history),
            'template_count': len(self.element_templates)
        }
    
    def reset(self):
        """Reset the procedural generator."""
        self.next_element_id = 0
        self.generation_seeds.clear()
        self.mutation_history.clear()
        self.current_seed = random.random()
        self.base_complexity = 0.3
        self.complexity_growth_rate = 0.05
        self.seed_evolution_rate = 0.01
