# Prior-art boundary

## What is established

| Source | Established content used here | Boundary with AI-MATH-0001 |
|---|---|---|
| [Araújo--Konieczny, *Semigroups of transformations preserving an equivalence relation and a cross-section*](https://doi.org/10.1081/AGB-120029913) | Transformations preserving a retraction's kernel partition and cross-section form the centralizer of that idempotent. | This is the abstract centralizer envelope for \(E_k\); we do not claim it. |
| [Araújo--Konieczny, *Automorphism groups of centralizers of idempotents*](https://doi.org/10.1016/S0021-8693(03)00499-X) | Describes the units inducing automorphisms of an idempotent centralizer. | The compatible-bijection centralizer formula below is an explicit rooted-tree specialization, not a new general units theory. |
| [André--Araújo--Konieczny, *Regular centralizers of idempotent transformations*](https://doi.org/10.1007/s00233-010-9274-6) | Structural and idempotent-generation results for regular centralizers of idempotent transformations. | We use centralizer language but do not claim the general theory. |
| [Maddox, *Semigroups uniquely determined by one-sided identity and zero sets*](https://arxiv.org/abs/2410.23473) | For an idempotent \(e\), the elements satisfying \(ae=ea=e\) form the maximum subsemigroup containing \(e\) as a two-sided zero. | PEF-001 is known; novelty is not attached to the abstract zero fiber. |
| [Anashin, *Ergodic Transformations of the Space of p-adic Integers*](https://arxiv.org/abs/math/0602083) | Compatible maps are exactly the 1-Lipschitz maps preserving all congruences; finite residue maps encode p-adic dynamics. | We do not claim the compatible-map model. |
| [Grigorchuk–Savchuk, *Solenoid Maps, Automatic Sequences, Van Der Put Series, and Mealy-Moore Automata*](https://arxiv.org/abs/2006.02316) | Endomorphisms of a rooted regular tree correspond to 1-Lipschitz maps; tree automorphisms are p-adic isometries. | We do not claim the rooted-tree interpretation or section language. |
| [Ahmed–Savchuk, *Endomorphisms of regular rooted trees induced by polynomials*](https://arxiv.org/abs/1711.06735) | Polynomial tree sections remain polynomial of the same degree, with an explicit Taylor-type section formula. | The finite Hasse profile in PEF-006 is a truncation corollary, not the discovery. |
| [desJardins–Zieve, *Polynomial Mappings mod p^n*](https://arxiv.org/abs/math/0103046) | Return maps and affine rescalings are used to analyze lifts of polynomial cycles modulo prime powers. | We do not claim invention of return sections or cycle lifting. |
| [Bernhardt–Niemeyer–Rober–Wollenhaupt, *Conjugacy classes and centralisers in wreath products*](https://arxiv.org/abs/2107.04645) | Cycle products and conjugacy data organize invertible wreath products. | PEF-004a is a standard reversible baseline. |
| [Feng et al., *Presentations for singular wreath products*](https://arxiv.org/abs/1609.02441) | Noninvertible transformation wreath products and idempotent-generated singular structures are established objects. | We do not claim transformation-monoid or singular-wreath language. |

## Candidate contribution after independent priority audit

The zero-fiber decomposition, its count and decrement, and the
compatible-bijection centralizer are elementary specializations of the
established machinery above. They are not claimed as independent novelties.
The potentially new content is the narrower combination of:

1. an all-nonconstant family in which **every marked return is the same
   nonconstant map**;
2. exact pairwise separation under the translation gauge forced by
   residue-representative changes;
3. a centralizer-restricted lower bound under arbitrary compatible phase gauges;
4. the resulting resolution-versus-erasure spectrum across the explicit
   digit-retraction zero fibers.

The abstract zero-fiber lemma is established semigroup theory. The priority
question is not whether the elementary specialization can be derived, but
whether the exact translation-gauge application and combined return-fiber
statement have appeared before. A bounded independent search did not find an
exact anticipation, but judged the work incremental and in need of specialist
review before submission.

## Search strategy and result

Searches covered p-adic return maps, rooted-tree sections and states, automaton
functions, idempotent centralizers, one-sided zero sets, cycle products in
wreath products, singular wreath products, transformation monoids, and
information/counting formulations. These searches found the ingredients above
but no source matching the compatible-tree filtration/count together with the
fixed-nonconstant-return family and centralizer-aware gauge bound.

That negative search result has only moderate evidentiary value. A specialist in finite transformation monoids, self-similar groups, or p-adic dynamics may know a theorem that subsumes the construction. The packet remains `candidate` until that review occurs.

## Claims deliberately not made

- The return map is not new.
- A rooted-tree section is not new.
- The reversible holonomy classification is not new.
- Truth-table-sized lower bounds for arbitrary compatible maps are not, by themselves, interesting novelty.
- The Hasse/Taylor compression of polynomial sections is not new.
- The theorem does not show that return-map methods fail for every coarse dynamical decision problem.
