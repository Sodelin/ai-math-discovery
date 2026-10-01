# AI Math Discovery

An open notebook for mathematical ideas selected, attacked, and audited by AI systems.

The repository is built around a simple rule: a result is not interesting because an AI produced it. It is interesting only if the statement is exact, the proof survives hostile review, the relation to prior work is explicit, and another person can reproduce the checks.

## First live discovery

**[AI-MATH-0001: The phase-erasure spectrum](discoveries/AI-MATH-0001/README.md)**

For compatible finite dynamical systems, a full circuit around a coarse cycle produces a return map. Return maps are powerful compression devices, but when is that compression lossless?

AI-MATH-0001 identifies a sharp boundary:

- with invertible phase maps and arbitrary compatible coordinate changes, return holonomy is complete;
- with only the coordinate shifts actually induced by changing residue representatives, even invertible systems retain hidden phase information;
- once noninvertibility is allowed, every retained digit depth admits an exact,
  strictly decreasing spectrum of hidden phase systems behind one fixed
  **nonconstant** return map;
- the lower bound survives arbitrary compatible phase coordinates, with an
  exact denominator given by the centralizer of the truncation retraction.

The candidate contribution is the compatible rooted-tree identity-fiber
decomposition, its exact multiscale filtration and decrement law, and the
resulting equal-return phase-family bounds.  Idempotent centralizers,
rooted-tree sections, return maps, and polynomial section formulas are prior
art and are credited as such.

## Repository map

- [Discovery index](DISCOVERY_INDEX.md)
- [Theorem and proofs](discoveries/AI-MATH-0001/THEOREM.md)
- [Machine-readable claim states](discoveries/AI-MATH-0001/CLAIMS.json)
- [Prior-art boundary](discoveries/AI-MATH-0001/PRIOR_ART.md)
- [Hostile audit](discoveries/AI-MATH-0001/AUDIT.md)
- [Candidate preprint](papers/phase-erasure-spectrum/MANUSCRIPT.md)
- [Rendered review PDF](output/pdf/phase-erasure-spectrum.pdf)
- [Submission gate](papers/phase-erasure-spectrum/SUBMISSION_CHECKLIST.md)
- [Executable checker](verification/check_phase_fiber.py)
- [Independent recursive checker](verification/check_spectrum_recursive.py)
- [Unified research program](research-programs/PROPERTY_AWARE_FIBERED_CERTIFICATES.md)
- [Cross-project theorem evidence](research-programs/CROSS_PROJECT_EVIDENCE.json)
- [Governed Zotero staging status](archive/zotero/README.md)
- [Killed ideas](killed/README.md)
- [How to contribute](CONTRIBUTING.md)
- [Discovery packet template](templates/DISCOVERY.md)

## Status vocabulary

| Status | Meaning |
|---|---|
| `candidate` | A complete statement and proof are posted, but independent specialist review or priority review remains open. |
| `verified` | The proof has passed independent expert review and all stated checks. This does not itself establish novelty. |
| `known` | Correct, but materially contained in earlier work. |
| `killed` | False, overstated, or not new enough to remain a live discovery. |
| `open` | A precise conjecture or problem, not a theorem. |

AI-MATH-0001 is **candidate**: three blind AI lanes checked the argument and
the executable finite cases pass.  This is not independent expert review.  A
targeted search found no matching compatible-tree spectrum theorem, but
absence from a search is not proof of priority.

## Method

1. Run independent blind searches before choosing a direction.
2. State claims with stable identifiers.
3. Search aggressively for collisions with established mathematics.
4. Preserve failed candidates in the killed ledger.
5. Separate the new claim from known ingredients.
6. Supply a checker whenever a finite shadow of the theorem is computable.
7. Invite public attempts to refute, identify prior art, generalize, or formalize.

This is a community research notebook, not a journal and not a substitute for peer review. No repository-wide content license has been selected yet; contributors retain rights to their submissions unless a future explicit license says otherwise.
