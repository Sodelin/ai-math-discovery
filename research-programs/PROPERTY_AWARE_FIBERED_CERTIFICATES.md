# Property-aware fibered certificates

**Status:** `open synthesis`<br>
**Date:** 2026-08-30<br>
**Scope:** a common target for AI-MATH-0001 and the audited Collatz certificate
work; not a new field, not a Collatz proof, and not a theorem by aggregation.

## The proposed object

The smallest honest unifier is a finite or regular symbolic controller over an
unbounded proof-relevant arithmetic or phase fiber.  Every accepted
certificate must pass three logically separate gates:

1. **Exactness.** Guards, coverage, and trajectory or coalescence spans are
   universally valid.
2. **Observation adequacy.** Information discarded by the chosen observation
   is irrelevant to the particular property or certificate judgment being
   proved.
3. **Progress.** The retained information supports a well-founded rank or a
   globally valid trace condition.

The implication hierarchy is

\[
\text{lossless reconstruction}
\Longrightarrow
\text{property-specific adequacy}
\Longrightarrow
\text{certificate-specific sufficiency},
\]

and neither reverse implication is automatic.

A working specification is

\[
(X,f,Z;\ \mathcal C,\delta,\ell;\
\text{exact spans};\ \text{adequacy witness};\ \text{rank/trace}),
\]

where \(X,f,Z\) define the concrete dynamics and terminal property,
\((\mathcal C,\delta)\) is the control layer, \(\ell\) is the declared
observation, edge spans retain proof-relevant trajectories, the adequacy
witness is property-specific, and the last component supplies well-founded
progress.

## What the current results actually establish

| Result | Gate addressed | Exact conclusion | What remains open |
|---|---|---|---|
| AI-MATH-0001 / PEF-007 | observation, at the lossless level | At every truncation depth, one nonconstant return can erase an exactly counted compatible-tree phase fiber, including exponentially many full-gauge classes. | This does not show that termination or another coarse property fails to factor through returns. |
| Ranked-graph soundness (RG-SOUND-001) | exactness + progress | Exact entry coverage, exact coalescence progress, and a decreasing well-founded rank imply convergence. | No globally valid Collatz rank is known. |
| Hard-return observation obstruction (RG-RANK-OBS-001) | progress | A rank on the current hard-return system cannot factor only through the finite `(label,Q)` shadow. | Ranks using phase, carry, history, or an unbounded fiber remain open. |
| Finite-sensor and finite-complexity candidates (H-FCS/L15) | observation + progress | Several fixed finite sensor and bounded-horizon certificate architectures fail on exact positive shadows. | External specialist review and formalization are still required for the working candidates. |
| Arithmetic Orbit Geometry (AOG) | exactness + observation transport + a progress falsifier | Lean proves exact dyadic contact pullback when the center is transported, identifies the first contact threshold with parity, and proves that fixed-center contact is not a stepwise nonincreasing rank; a parametric genuine Collatz family witnesses arbitrarily deep one-step recharge at the unit center. | There is no property-specific compression theorem or global trace certificate. The exact theorem names, axiom audit, and build target are frozen in `CROSS_PROJECT_EVIDENCE.json`; canonical Collatz publication is separate. |
| Classical Collatz phase-language saturation | observation sanity check | Every finite accelerated valuation word occurs; even after a fixed hard-return prefix, every finite suffix occurs. An autonomous phase predictor therefore cannot have finitely many states. | This is largely classical full-shift/parity-vector theory and is not a termination obstruction. |

The Collatz statements above are maintained and audited in
[Sodelin/Collatz-Conjecture-Work](https://github.com/Sodelin/Collatz-Conjecture-Work).
They are cited here as scoped inputs, not silently promoted by this synthesis.

## The precise Collatz target

The open construction problem is:

> Refine the current `(hard label,Q)` observation with enough phase or coset
> information to validate every guard and comparison, prove that this record is
> property-sufficient rather than hidden full history, and exhibit a finite
> global trace certificate.

A successful result must therefore do all of the following:

- retain exact source cosets and guarded orbit spans;
- state which information is erased;
- prove a target-specific adequacy theorem for that erasure;
- expose, rather than assume, the final well-founded trace;
- survive known shadow-cycle, finite-sensor, and bounded-horizon falsifiers.

The formal contact result sharpens the last point: covariance after moving the
center is an exactness theorem, whereas failure at a fixed center is a progress
obstruction.  Neither fact supplies observation adequacy.  Conflating those
three roles would reproduce the gap this framework is meant to expose.

## A hard-prefix sanity check

For the accelerated odd Collatz map

\[
U(n)=\frac{3n+1}{2^{v_2(3n+1)}},
\]

the internal Route-AB family

\[
h_u=7307+8192u,
\qquad
F(h_u)=m_u=3083+3456u
\]

has the exact three-step continuation

\[
U^3(m_u)=1301+1458u.
\]

Because \(729\) is invertible modulo every power of two, the terminal
progression meets every odd residue class at every finite binary depth.  The
classical parity-vector correspondence then realizes every finite valuation
suffix.  Globally, an input-free autonomous observer predicting \(H\) binary
growth/descent labels needs at least \(2^H\) states; restricted to the displayed
hard-prefix family, the corresponding bound is \(2^{H-3}\).

This is a diagnostic, not headline novelty.  Valuation-word cylinders and
their affine images are established in the Collatz structure theorem, and
finite-prefix freedom neither produces a divergent orbit nor rules out finite
control with an unbounded digit tape.

## Publication boundary

The currently defensible standalone mathematical note is AI-MATH-0001.  A
general certificate-theory paper would first need:

- a formal target-specific adequacy predicate;
- a general finite-shadow-cycle obstruction and a checked soundness theorem;
- at least two unrelated non-Collatz examples;
- a theorem beyond ordinary well-founded induction;
- a collision audit against abstract interpretation, CEGAR, size-change
  termination, cyclic proofs, holonomy, and singular wreath products.

Until those obligations are met, “property-aware fibered certificates” is a
useful research program and review checklist, not a claimed new theory.
