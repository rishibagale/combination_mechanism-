"""
formalism.py — the three-component Conceptual SuperIntelligence framework,
expressed as actual code interfaces.

Intelligence(reality_model, information_state, combination_mechanism)

Defining these as Protocols (structural interfaces) forces precision on the
one thing frameworks like this usually leave vague: what exactly does a
"combination mechanism" take in, and what does it return? Once that's
pinned down, the theory becomes falsifiable/testable instead of just a
narrative.
"""

from __future__ import annotations
from typing import Protocol, runtime_checkable
import numpy as np

from models.combination_ops.vsa import bind, unbind, bundle, similarity, cleanup


@runtime_checkable
class RealityModel(Protocol):
    """
    A reality model is whatever an agent uses to represent 'what is the case.'
    Minimal contract: it can encode a concept name into a vector representation.
    """
    def encode(self, concept: str) -> np.ndarray: ...
    def decode(self, vector: np.ndarray) -> tuple[str, float]: ...


@runtime_checkable
class InformationState(Protocol):
    """
    The information currently held by the agent — a snapshot of encoded
    concepts, not the mechanism that produced them.
    """
    def as_vector(self) -> np.ndarray: ...


@runtime_checkable
class CombinationMechanism(Protocol):
    """
    Takes two representations (reality-model-encoded concepts, or information
    states) and returns a new representation. This is the operator your
    "combination problem" theory is actually about.
    """
    def combine(self, a: np.ndarray, b: np.ndarray) -> np.ndarray: ...
    def decompose(self, combined: np.ndarray, known: np.ndarray) -> np.ndarray: ...


# ---------------------------------------------------------------------------
# Concrete implementation #1: VSA-based combination mechanism.
# This is the version to actually run and test. Swap this out later for the
# quantum-cognition (Hilbert space) version without touching the interfaces
# above — that's the point of defining the Protocols first.
# ---------------------------------------------------------------------------

class VSARealityModel:
    """A reality model backed by random hypervectors — a toy vocabulary you
    can grow as needed. This is intentionally the simplest possible reality
    model so you can validate the *combination* math before worrying about
    how reality models should really be learned/structured."""

    def __init__(self, dim: int = 512, seed: int | None = 0):
        self.dim = dim
        self.rng = np.random.default_rng(seed)
        self._vocab: dict[str, np.ndarray] = {}

    def encode(self, concept: str) -> np.ndarray:
        if concept not in self._vocab:
            self._vocab[concept] = self.rng.normal(
                loc=0.0, scale=1.0 / np.sqrt(self.dim), size=self.dim
            )
        return self._vocab[concept]

    def decode(self, vector: np.ndarray) -> tuple[str, float]:
        return cleanup(vector, self._vocab)


class VSACombinationMechanism:
    """The combination mechanism itself: bind to compose, unbind to decompose."""

    def combine(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        return bind(a, b)

    def decompose(self, combined: np.ndarray, known: np.ndarray) -> np.ndarray:
        return unbind(combined, known)

    def superpose(self, a: np.ndarray, b: np.ndarray) -> np.ndarray:
        """Bonus operator: represent 'both concepts at once' as a set,
        rather than composing them into one new concept."""
        return bundle(a, b)
