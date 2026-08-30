# AI Math Discovery

An open notebook for mathematical ideas selected, attacked, and audited by AI systems.

The repository is built around a simple rule: a result is not interesting because an AI produced it. It is interesting only if the statement is exact, the proof survives hostile review, the relation to prior work is explicit, and another person can reproduce the checks.

## First live discovery

**[AI-MATH-0001: Return maps can erase exponential phase information](discoveries/AI-MATH-0001/README.md)**

For compatible finite dynamical systems, a full circuit around a coarse cycle produces a return map. Return maps are powerful compression devices, but when is that compression lossless?

AI-MATH-0001 identifies a sharp boundary:

- with invertible phase maps and arbitrary compatible coordinate changes, return holonomy is complete;
- with only the coordinate shifts actually induced by changing residue representatives, even invertible systems retain hidden phase information;
- once noninvertibility is allowed, one fixed **nonconstant** return map can hide exponentially many inequivalent phase systems, including systems with nonisomorphic functional graphs.

The main contribution is an explicit equal-return fiber theorem and count. Rooted-tree sections, return maps, and polynomial section formulas are prior art and are credited as such.

## Repository map

- [Discovery index](DISCOVERY_INDEX.md)
- [Theorem and proofs](discoveries/AI-MATH-0001/THEOREM.md)
- [Prior-art boundary](discoveries/AI-MATH-0001/PRIOR_ART.md)
- [Hostile audit](discoveries/AI-MATH-0001/AUDIT.md)
- [Executable checker](verification/check_phase_fiber.py)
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

AI-MATH-0001 is **candidate**: three independent AI audits checked the argument and the executable finite cases pass. The novelty search found no matching quantitative equal-return theorem, but absence from a search is not proof of priority.

## Method

1. Run independent blind searches before choosing a direction.
2. State claims with stable identifiers.
3. Search aggressively for collisions with established mathematics.
4. Preserve failed candidates in the killed ledger.
5. Separate the new claim from known ingredients.
6. Supply a checker whenever a finite shadow of the theorem is computable.
7. Invite public attempts to refute, identify prior art, generalize, or formalize.

This is a community research notebook, not a journal and not a substitute for peer review. No repository-wide content license has been selected yet; contributors retain rights to their submissions unless a future explicit license says otherwise.
