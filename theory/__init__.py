"""
Theory package for the conceptual framework.

This package contains:
- formalism: Protocol definitions and concrete VSA implementations
"""

from theory.formalism import VSARealityModel, VSACombinationMechanism
from models.combination_ops.vsa import bind, unbind, bundle, similarity, cleanup

__all__ = [
    "VSARealityModel",
    "VSACombinationMechanism",
    "bind",
    "unbind",
    "bundle",
    "similarity",
    "cleanup",
]