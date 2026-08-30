# KILLED-0003: Window-count termination hierarchy

**Disposition:** `killed`  
**Date:** 2026-08-30

## Proposed idea

Build a strict hierarchy of finite-memory termination invariants by counting subwords in windows of length \(k\), with explicit pairs separated only at level \(k+1\).

## Kill condition

The construction is established k-abelian word theory. The proposed separating blocks occur essentially verbatim in prior work, and standard results already characterize equality from bounded factor counts.

Decisive references:

- [Karhumäki–Saarela–Zamboni, *On a generalization of Abelian equivalence and complexity of infinite words*](https://arxiv.org/abs/1301.5104);
- [Rewriting and k-abelian equivalence](https://arxiv.org/abs/1605.03319);
- [Saarela, *Separating Many Words by Counting*](https://www.utupub.fi/bitstream/handle/10024/168638/ssf.pdf?isAllowed=y&sequence=1).

## Surviving lesson

Any termination application should cite k-abelian equivalence and focus on a genuinely new interaction with rewrite orders, rather than claiming the factor-count hierarchy itself.
