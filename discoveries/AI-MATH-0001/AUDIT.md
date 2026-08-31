# Hostile audit

## Audit outcome

The theorem packet passed three blind AI proof lanes and finite exhaustive
checks.  Those lanes are not independent expert review.  Its mathematical
status is `candidate`, not `verified`, because no external specialist has yet
reviewed the proof or priority claim.

Three additional bounded reviews were run against one frozen packet. The
proof review found no defect in PEF-001 through PEF-007, but found that the
lossless-description corollary had incorrectly included unrestricted
variable-length binary strings; the theorem and manuscript now restrict the
displayed ceiling bound to fixed-length or prefix-free codes. The prior-art
review returned `REVISE CLAIMS`: most algebraic components are elementary
specializations of known idempotent-centralizer and rooted-tree machinery,
while exact translation-gauge separation remains the strongest plausibly new
application. The publication review returned `SEEK SPECIALIST REVIEW FIRST`.

## How the direction changed

The search did not begin with p-adic phase fibers. Three earlier candidates were discarded:

1. a proof-transport obstruction collapsed to standard graph synchronization and naturality;
2. “finite return jets” were recognized as classical rooted-tree sections, and one return section was shown not to retain phase-resolved transients;
3. a word-window hierarchy collided exactly with k-abelian word theory.

The second failure exposed the live question: how much phase information can identical return data hide? Independent audits then strengthened the first zero-map example into the nonconstant absorbing-retraction family and the full-gauge bound now stated.

## Proof checks

| Check | Result |
|---|---|
| Count of all compatible maps on \(X_r\) | confirmed digitwise |
| Count of zero-fixing compatible maps | confirmed digitwise |
| Characterization, direct-product structure, and count of every \(K_{E_k}\) | confirmed by three blind lanes |
| Strict filtration and decrement law | confirmed algebraically and in all depths of the mod-8 regression |
| Every selected phase map is nonconstant | confirmed by image-size argument |
| Every marked return is \(E\) | confirmed by two-sided absorption |
| Translation-gauge separation | confirmed; the \(r\ge2\) hypothesis is essential in the last step |
| Centralizer size and full-gauge orbit lower bound | confirmed from rooted-tree sections and return conjugacy |
| Asymptotic positivity condition | confirmed from exact logarithms |
| Realizability above a compatible quotient cycle | confirmed; arbitrary abstract cycle lengths are not assumed |
| Reversible holonomy baseline | confirmed and marked as standard |
| Polynomial cutoff \(K=\min(d,\lceil r/n\rceil)\) | confirmed; restricted to \(F\in\mathbb Z_p[X]\) |
| Lossless binary-description corollary | corrected after a fourth independent audit: the ceiling bound requires fixed-length or prefix-free codewords; unrestricted variable-length strings were removed from scope |

## Executable checks

Run:

```bash
python verification/check_phase_fiber.py
python verification/check_spectrum_recursive.py
python verification/check_repository.py
```

The phase checker exhaustively verifies:

- compatible-map and \(K_E\) counts for \((p,r)=(2,2)\);
- every retained depth, identity-fiber count, strict decrement, and two-phase
  translation separation for \((p,r)=(2,3)\);
- a separately implemented recursive-tree generator reproduces the
  \((256,16,1)\) identity-fiber spectrum;
- all \(3^3=27\) normalized four-phase portraits have return \(E\) and distinct translation-gauge-plus-rotation orbits;
- the same 27 portraits form exactly 14 full compatible-gauge classes, while
  the proved centralizer bound guarantees at least 2;
- the mod-8 pair has identical marked returns and nonisomorphic functional graphs;
- a small invertible identity-return witness survives representative-translation gauge.

Finite checks do not prove the general theorem. They are regression tests for definitions, composition order, gauge indexing, and smallest examples.

## Scope guards

- “Exponential” refers to the required fixed-length or prefix-free lossless auxiliary bit count as a function of depth \(r\), or equivalently to an exponential number of classes in \(p^r\).
- The exact pairwise result uses representative translations and cyclic re-pointing.
- The full-gauge result is a lower bound, not pairwise separation of the displayed normalized family.
- The encoding corollary applies to fixed-length or prefix-free lossless reconstruction. It does not cover arbitrary variable-length codewords, interactive protocols, side access to the original tuple, randomized error, or a certificate for a coarser property.
- Identical returns imply incompleteness for phase-resolved structure. They do not imply that return-map arguments cannot prove termination or minimality under additional hypotheses.
- A directed cycle has cyclic, not dihedral, re-pointing symmetry.
- The polynomial profile is sufficient, not necessarily minimal or canonical.

## Known weak points inviting review

1. The general centralizer and zero-subsemigroup skeleton is established; a
   specialist may still recognize the compatible-tree spectrum as a routine
   corollary of a stronger theorem not found in the search.
2. The full-gauge lower bound uses the exact retraction centralizer as an orbit
   upper bound, but it is not an exact orbit classification.
3. Other natural gauges—affine, analytic, or arbitrary set bijections—may
   create different boundaries.
4. The most useful next theorem would classify which coarse dynamical
   properties factor through return data despite phase erasure.

## Reproducibility record

- Date: 2026-08-30
- Independent blind lanes: foundations, dynamics, representation; a fourth
  proof audit found and delimited the variable-length encoding defect
- General theorem checker: dependency-free Python
- Publication status: external audit requested through the repository issue tracker
