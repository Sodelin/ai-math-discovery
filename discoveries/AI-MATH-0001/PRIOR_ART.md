# Prior-art boundary

## What is established

| Source | Established content used here | Boundary with AI-MATH-0001 |
|---|---|---|
| [Anashin, *Ergodic Transformations of the Space of p-adic Integers*](https://arxiv.org/abs/math/0602083) | Compatible maps are exactly the 1-Lipschitz maps preserving all congruences; finite residue maps encode p-adic dynamics. | We do not claim the compatible-map model. |
| [Grigorchuk–Savchuk, *Solenoid Maps, Automatic Sequences, Van Der Put Series, and Mealy-Moore Automata*](https://arxiv.org/abs/2006.02316) | Endomorphisms of a rooted regular tree correspond to 1-Lipschitz maps; tree automorphisms are p-adic isometries. | We do not claim the rooted-tree interpretation or section language. |
| [Ahmed–Savchuk, *Endomorphisms of regular rooted trees induced by polynomials*](https://arxiv.org/abs/1711.06735) | Polynomial tree sections remain polynomial of the same degree, with an explicit Taylor-type section formula. | The finite Hasse profile in PEF-006 is a truncation corollary, not the discovery. |
| [desJardins–Zieve, *Polynomial Mappings mod p^n*](https://arxiv.org/abs/math/0103046) | Return maps and affine rescalings are used to analyze lifts of polynomial cycles modulo prime powers. | We do not claim invention of return sections or cycle lifting. |
| [Bernhardt–Niemeyer–Rober–Wollenhaupt, *Conjugacy classes and centralisers in wreath products*](https://arxiv.org/abs/2107.04645) | Cycle products and conjugacy data organize invertible wreath products. | PEF-004a is a standard reversible baseline. |
| [Feng et al., *Presentations for singular wreath products*](https://arxiv.org/abs/1609.02441) | Noninvertible transformation wreath products and idempotent-generated singular structures are established objects. | We do not claim transformation-monoid or singular-wreath language. |

## Candidate contribution

The potentially new content is the combination of:

1. the explicit low-digit retraction \(E\) and exact bi-stabilizer count \(|K_E|=p^{S_r-pr}\);
2. an all-nonconstant family in which **every marked return is the same nonconstant map**;
3. exact pairwise separation under the translation gauge forced by residue-representative changes;
4. a quantitative lower bound that survives quotient by the full compatible-bijection gauge in explicit realizable regimes;
5. the resulting reversible/full-gauge versus irreversible phase-information boundary.

The abstract absorbing-retraction lemma is elementary and may well be folklore. The novelty claim is not “a new holonomy theory”; it is the explicit finite compatible-map fiber theorem and count.

## Search strategy and result

Searches covered p-adic return maps, rooted-tree sections and states, automaton functions, cycle products in wreath products, singular wreath products, transformation monoids, and information/counting formulations. These searches found the ingredients above but no source matching the fixed-nonconstant-return p-adic count or its full-gauge lower bound.

That negative search result has only moderate evidentiary value. A specialist in finite transformation monoids, self-similar groups, or p-adic dynamics may know a theorem that subsumes the construction. The packet remains `candidate` until that review occurs.

## Claims deliberately not made

- The return map is not new.
- A rooted-tree section is not new.
- The reversible holonomy classification is not new.
- Truth-table-sized lower bounds for arbitrary compatible maps are not, by themselves, interesting novelty.
- The Hasse/Taylor compression of polynomial sections is not new.
- The theorem does not show that return-map methods fail for every coarse dynamical decision problem.
