# KILLED-0002: Finite return jets

**Disposition:** `killed`  
**Date:** 2026-08-30

## Proposed idea

Given a cycle modulo \(p^n\), rescale the return map on its residue ball and retain the induced map modulo \(p^r\). The draft called this a finite return jet and proposed it as a new exact local certificate.

## Kill condition

The object is the classical section or state of a rooted-tree endomorphism. Polynomial section formulas and p-adic cycle-return rescalings are explicit in:

- [Ahmed–Savchuk, *Endomorphisms of regular rooted trees induced by polynomials*](https://arxiv.org/abs/1711.06735);
- [desJardins–Zieve, *Polynomial Mappings mod p^n*](https://arxiv.org/abs/math/0103046);
- [Fan–Liao, *On minimal decomposition of p-adic polynomial dynamical systems*](https://arxiv.org/abs/1010.5583);
- [Grigorchuk–Savchuk on solenoid maps and automata](https://arxiv.org/abs/2006.02316).

The draft also overstated completeness. One marked return section records the \(\ell\)-step dynamics in one phase fiber, but it does not reconstruct the one-step transitions through all \(\ell\) phase fibers.

## Decisive counterexample

Two phase tuples can have the same return composition while different intermediate maps create different one-step functional graphs. This defect became the question answered by [AI-MATH-0001](../discoveries/AI-MATH-0001/README.md).

## Surviving lesson

The return section remains useful prior art. The new question is not how to rename it, but how much information the return observable erases and when that loss can be controlled.
