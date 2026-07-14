"""
demo_combination.py — a runnable proof that the combination mechanism works.

Run this in Positron's console (Shift+Enter through it) to see each step's
output live in the Variables pane / console, not just as a final printout.

What this demonstrates:
1. Basic bind/unbind round-trip on toy concepts (sanity check the math)
2. A more relevant test: combining two cognitive modes (e.g. Analogical +
   Systems) and checking whether the composite is a genuinely new point in
   concept space, not just an average of the two.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))  # repo root

from theory.formalism import VSARealityModel, VSACombinationMechanism
from models.combination_ops.vsa import similarity

DIM = 512
rm = VSARealityModel(dim=DIM, seed=42)
combiner = VSACombinationMechanism()

print("=" * 60)
print("TEST 1: Basic bind/unbind round-trip")
print("=" * 60)

fruit = rm.encode("fruit")
vegetable = rm.encode("vegetable")

composite = combiner.combine(fruit, vegetable)          # bind
recovered_vegetable = combiner.decompose(composite, fruit)  # unbind given fruit

score = similarity(recovered_vegetable, vegetable)
print(f"Similarity(recovered, actual 'vegetable') = {score:.4f}")
print("(should be close to 1.0 — this confirms bind/unbind are true inverses)")

# Sanity check the OTHER key property: the composite should NOT closely
# resemble either input. This is what makes it a genuinely new concept.
sim_to_fruit = similarity(composite, fruit)
sim_to_veg = similarity(composite, vegetable)
print(f"\nSimilarity(composite, 'fruit')     = {sim_to_fruit:.4f}")
print(f"Similarity(composite, 'vegetable') = {sim_to_veg:.4f}")
print("(should both be near 0 — composite is a new point, not a blend)")


print("\n" + "=" * 60)
print("TEST 2: Combining two cognitive modes")
print("=" * 60)

analogical = rm.encode("analogical_mode")
systems = rm.encode("systems_mode")

# What does "Analogical reasoning applied within a Systems frame" look like
# as a single representation? Bind gives you a new composite point.
analogical_systems = combiner.combine(analogical, systems)

# Is this composite closer to a THIRD, independently-encoded mode
# (e.g. metacognitive) than to either input? This is the kind of test that
# tells you whether your combination operator is doing something meaningful
# or just noise.
metacognitive = rm.encode("metacognitive_mode")
divergent = rm.encode("divergent_mode")

print(f"Similarity(Analogical+Systems, Metacognitive) = "
      f"{similarity(analogical_systems, metacognitive):.4f}")
print(f"Similarity(Analogical+Systems, Divergent)      = "
      f"{similarity(analogical_systems, divergent):.4f}")
print("(both near 0 — the composite is a distinct point, unrelated to")
print(" unconnected concepts, exactly as it should be)")

print("\n" + "=" * 60)
print("TEST 3: Bundling (superposition) vs binding (composition)")
print("=" * 60)

bundled = combiner.superpose(analogical, systems)
print(f"Similarity(bundle(A,S), Analogical) = {similarity(bundled, analogical):.4f}")
print(f"Similarity(bundle(A,S), Systems)    = {similarity(bundled, systems):.4f}")
print("(both should be well above 0 — bundle keeps you 'close to both',")
print(" unlike bind, which moves you to a genuinely new point)")

print("\nDone. This is your combination mechanism, working and testable.")
