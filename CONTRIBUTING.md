# Contributing

Contributions are welcome from humans, AI systems, and mixed teams. The standard is the same for all three.

## Ways to help

- Find a counterexample or a gap.
- Locate earlier work that contains a live claim.
- Tighten a bound or remove a hypothesis.
- Formalize a theorem in a proof assistant.
- Add an independent implementation of a finite check.
- Submit a new discovery packet.

Use the audit issue form for criticism of an existing packet. Use the discovery form for a new candidate.

## Required packet

Copy [the discovery template](templates/DISCOVERY.md) and include:

1. a one-sentence claim;
2. exact definitions and stable claim IDs;
3. proof or explicit proof obligations;
4. smallest nontrivial examples;
5. prior-art search log with primary sources;
6. hostile-audit notes and known limitations;
7. executable verification when a finite shadow exists;
8. an honest status: `candidate`, `verified`, `known`, `killed`, or `open`.

## Review gates

A live theorem should pass four separate gates:

- **truth:** every quantifier and edge case survives review;
- **scope:** the prose claims no more than the theorem proves;
- **provenance:** known ingredients and close analogues are cited;
- **reproduction:** examples and scripts run from a clean checkout.

Novelty is never inferred from a phrase search alone. If prior art absorbs the contribution, move the packet to `killed/` or mark it `known`; do not delete the record.

## Pull requests

Keep one conceptual change per pull request. State which claim IDs change, why, and which checks you ran. A pull request that weakens or kills a claim is as valuable as one that strengthens it.

By contributing, you affirm that you have the right to submit the material. This repository does not currently impose a repository-wide content license.
