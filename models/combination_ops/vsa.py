"""
vsa.py — Vector Symbolic Architecture primitives.

This is the mathematical core of the "combination mechanism": a small set of
algebraic operators for combining, composing, and decomposing high-dimensional
vector representations of concepts.

Three operators, three jobs:
    bind(a, b)    -> combine two concepts into one (composition)
    unbind(c, a)  -> recover b from bind(a, b), given a (decomposition / query)
    bundle(a, b)  -> superpose two concepts into a set-like representation

Implementation choice: circular convolution binding (Plate, 1995 — Holographic
Reduced Representations). Done in the Fourier domain, where circular
convolution becomes elementwise multiplication — this is both mathematically
clean and cheap to compute (O(n log n) via FFT instead of O(n^2)).

No deep learning framework required. Pure numpy. Runs fine on 8GB RAM at any
dimensionality you'd realistically explore by hand (hundreds to low thousands).
"""

from __future__ import annotations
import numpy as np


def random_vector(dim: int, rng: np.random.Generator | None = None) -> np.ndarray:
    """
    Sample a random hypervector to represent an atomic concept.

    Drawn from a normal distribution with variance 1/dim. This specific
    scaling (not just N(0,1)) is what keeps binding numerically stable under
    repeated composition — see Plate (1995) and the HRR literature notes in
    the theory/ folder.
    """
    rng = rng or np.random.default_rng()
    return rng.normal(loc=0.0, scale=1.0 / np.sqrt(dim), size=dim)


def bind(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    Combine two concept vectors into a single composite vector.

    This is the core "combination mechanism" operator. Implemented as
    circular convolution, computed via FFT:
        bind(a, b) = IFFT( FFT(a) * FFT(b) )

    Properties that matter for a cognitive architecture:
    - Commutative: bind(a, b) == bind(b, a)
    - The result is dissimilar to both a and b (this is what makes it a true
      *new* concept rather than a blend/average — same intuition as the
      "Fruit Vegetable" example not resembling Fruit or Vegetable alone)
    - Invertible given one of the two inputs (see unbind)
    """
    fa = np.fft.fft(a)
    fb = np.fft.fft(b)
    return np.real(np.fft.ifft(fa * fb))


def unbind(c: np.ndarray, a: np.ndarray) -> np.ndarray:
    """
    Recover b (approximately) from c = bind(a, b), given a.

    This is decomposition / querying: "given the composite concept and one
    of its components, what was combined with it?"

    Implemented via approximate inverse in the Fourier domain. Exact inverse
    requires a to have no zero-magnitude frequency components; in practice
    with random vectors this is a measure-zero event, so it's safe.
    """
    fc = np.fft.fft(c)
    fa = np.fft.fft(a)
    return np.real(np.fft.ifft(fc / fa))


def bundle(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    Superpose two concepts into a set-like representation.

    Implemented as simple elementwise addition. Unlike bind, the result
    IS similar to both inputs — this is the "both at once" operator, useful
    for representing collections/sets of concepts rather than a single new
    composite concept.
    """
    return a + b


def similarity(a: np.ndarray, b: np.ndarray) -> float:
    """
    Cosine similarity between two vectors. Used to check whether a decoded
    / unbound vector matches a known concept in your vocabulary.
    """
    denom = (np.linalg.norm(a) * np.linalg.norm(b))
    if denom == 0:
        return 0.0
    return float(np.dot(a, b) / denom)


def cleanup(query: np.ndarray, vocabulary: dict[str, np.ndarray]) -> tuple[str, float]:
    """
    Given a (possibly noisy) query vector, find the closest known concept
    in a vocabulary of {name: vector} and return (best_match_name, score).

    This is the step that turns "some vector we computed" back into
    "an interpretable concept name" — essential for making the math legible
    when you write this up, and for debugging whether your combination
    mechanism is actually preserving meaningful structure.
    """
    best_name, best_score = None, -np.inf
    for name, vec in vocabulary.items():
        score = similarity(query, vec)
        if score > best_score:
            best_name, best_score = name, score
    return best_name, best_score
