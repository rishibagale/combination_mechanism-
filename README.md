# combination-mechanism

A small, dependency-light implementation of **Vector Symbolic Architecture
(VSA)** operators — a mathematical way to combine two concepts into a new
concept, and reverse the process to recover one from the other.

No idea currently exists in isolation. Minds constantly merge separate
concepts — physics and geometry into relativity, chemistry and cooking into
craft — but "combination" itself rarely gets a precise, testable definition.
This repo is an attempt to give it one: a small set of algebraic operators
for composing, superposing, and decomposing vector representations of
concepts, along with working code that proves the math holds up.

Available in both **Python** (numpy) and **TypeScript** (zero dependencies)
so it's usable in research notebooks or directly in a web app.

## What it does

Three operators:

| Operator | What it does | Analogy |
|---|---|---|
| `bind(a, b)` | Combines two concepts into a genuinely *new* one | "Fruit" + "Vegetable" → a distinct concept, not an average of the two |
| `unbind(c, a)` | Recovers one component from a composite, given the other | "I know the combination and one ingredient — what was the other?" |
| `bundle(a, b)` | Superposes two concepts into a set-like representation | "Both of these at once," not a new concept |

Implemented via **circular convolution** in the Fourier domain (Plate,
1995 — Holographic Reduced Representations), which is what makes `bind` and
`unbind` true algebraic inverses of each other, and what guarantees a
composite concept doesn't just resemble a blend of its parts.

## Quick start

**Python**
```bash
pip install numpy
python3 experiments/demo_combination.py
```

**TypeScript**
```ts
import { randomVector, bind, unbind, similarity } from "./models/combination_ops/vsa";

const fruit = randomVector(512, 1);
const vegetable = randomVector(512, 2);

const composite = bind(fruit, vegetable);
const recovered = unbind(composite, fruit);

console.log(similarity(recovered, vegetable)); // ≈ 1.0 — true inverse
```

Both implementations produce identical behavior: the round-trip similarity
is ≈1.0, and a composite concept sits far from both of its inputs (~0
similarity) — proof that `bind` produces something genuinely new rather
than an average.

## Structure

```
theory/formalism.py          Abstract interfaces (RealityModel, CombinationMechanism)
                              + a concrete VSA-based implementation
models/combination_ops/
  ├── vsa.py                 Core operators (Python / numpy)
  └── vsa.ts                 Core operators (TypeScript, zero deps)
experiments/
  └── demo_combination.py    Runnable proof of the math
```

`theory/formalism.py` defines the operators behind small `Protocol`
interfaces on purpose — it forces a precise answer to "what exactly does a
combination mechanism take in, and what does it return?" before the math
gets fuzzy. Swap in a different backend (e.g. a quantum-cognition,
Hilbert-space formulation) without touching anything that depends on the
interface.

## Background & prior art

This implementation draws on:
- Plate, T. (1995). *Holographic Reduced Representations* — the binding
  operator this repo implements.
- Smolensky, P. (1990). *Tensor Product Variable Binding and the
  Representation of Symbolic Structures in Connectionist Systems* — the
  older role-filler formalism VSAs generalize.
- Aerts, D. et al. — quantum cognition's account of concept combination,
  a structurally different (Hilbert-space) approach worth comparing against.

This repo doesn't claim originality on the underlying math — VSA/HRR is
~30 years old and well-studied. What it offers is a small, readable,
dependency-light implementation in both Python and TypeScript, plus a
runnable proof you can inspect line by line.

## License

MIT — see [LICENSE](./LICENSE). Use it, fork it, build on it.

## Status

Early and exploratory. The TypeScript FFT is currently a naive O(n²) DFT,
not a true FFT — fine for occasional calls, not for tight loops at scale.
Contributions, corrections, and issues are welcome, especially from anyone
with deeper VSA or quantum-cognition background who can poke holes in the
approach.