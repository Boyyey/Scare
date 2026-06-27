"""
Shared types and enums for the existential horror game.
This module contains types used across multiple systems to avoid circular imports.
"""

from enum import Enum


class CognitivePhase(Enum):
    """The emotional trajectory of the player's cognitive state."""
    COHERENCE = 0      # Everything feels normal
    DOUBT = 1          # Player notices instability
    COGNITIVE_STRAIN = 2  # Cannot form stable mental map
    DISSOLUTION = 3    # Even understanding becomes impossible
