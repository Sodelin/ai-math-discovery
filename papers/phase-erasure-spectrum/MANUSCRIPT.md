# A Digit-Retraction Zero-Fiber Filtration and Large Return-Product Fibers in Finite Rooted-Tree Endomorphisms

**Author:** `[AUTHOR NAME — REQUIRED BEFORE SUBMISSION]`<br>
**Affiliation:** `[AFFILIATION OR "Independent researcher"]`<br>
**ORCID:** `[ORCID, if any]`<br>
**Contact:** `[EMAIL]`<br>
**Version:** Candidate preprint, 2026-08-30

> **Status notice.** This manuscript is a candidate preprint pending external
> specialist review of both the proof and the priority claim. The abstract
> semigroup facts used below are established prior art. The candidate
> contribution is limited to an explicit digit-retraction specialization,
> the all-nonconstant equal-return construction, its exact translation-gauge
> separation, and the resulting centralizer-restricted orbit bound. This is
> **not** a proof of the Collatz conjecture.

## Abstract

Let \(X_r=\mathbb Z/p^r\mathbb Z\), with \(p\) prime, and let
\(\operatorname{Comp}(X_r)\) be the monoid of maps preserving every
congruence modulo \(p^j\), equivalently the endomorphism monoid of the finite
rooted \(p\)-ary tree of depth \(r\). For \(1\le k\le r\), let
\(E_k(x)=x\bmod p^k\), with the residue represented in
\(\{0,\ldots,p^k-1\}\), and consider the two-sided zero fiber

\[
K_{E_k}=\{A\in\operatorname{Comp}(X_r):AE_k=E_kA=E_k\}.
\]

We prove the direct-product decomposition

\[
K_{E_k}\cong
\operatorname{Comp}_0(X_{r-k})^{p^k},
\]

where \(\operatorname{Comp}_0\) denotes zero-fixing compatible maps, and
obtain the exact cardinality

\[
|K_{E_k}|=p^{H_{p,r}(k)},\qquad
H_{p,r}(k)=p^k\!\left(\sum_{j=1}^{r-k}p^j-(r-k)\right).
\]

These monoids form a strict filtration whose exponent drops by exactly
\(p^k(p-1)(r-k)\) from level \(k\) to level \(k+1\). For every
\(\ell\ge2\), one may fix one phase edge to be \(E_k\) and choose each other
edge from \(K_{E_k}\setminus\{E_k\}\). This gives exactly
\((p^{H_{p,r}(k)}-1)^{\ell-1}\) all-nonconstant phase portraits with every
marked cyclic return equal to the same nonconstant retraction \(E_k\). We
prove pairwise separation under residue-representative translations and
cyclic re-pointing. Under arbitrary compatible phase coordinates, an exact
calculation of the retraction centralizer gives a sharper orbit lower bound
than division by the full automorphism group. The construction isolates a
multiscale information loss in return products: identical return data can
hide a rapidly growing family of inequivalent phase-resolved systems.

**Keywords:** rooted-tree endomorphisms; compatible maps; transformation
semigroups; idempotent centralizers; cyclic products; nonautonomous dynamics;
information loss

## 1. Introduction

A periodically driven finite dynamical system is naturally described by a
cyclic tuple of maps

\[
\mathbf A=(A_0,\ldots,A_{\ell-1}),
\]

where \(A_i\) advances phase \(i\) to phase \(i+1\) modulo \(\ell\). Sampling
once per period replaces this tuple by a cyclic product, or return map. When
all phase maps are invertible, this compression has a familiar and precise
limit: modulo arbitrary phasewise changes of coordinates, a portrait is
classified by the conjugacy class of one return product. Noninvertibility
changes the situation. A retraction may absorb many distinct phase maps, so a
single return can conceal phase-resolved structure.

This paper quantifies that concealment in the finite rooted-tree endomorphism
monoid. The setting is rigid enough for exact enumeration and broad enough to
include every congruence-preserving map on a prime-power residue ring. The
distinguished maps \(E_k\) retain the first \(k\) base-\(p\) digits and erase
the remaining \(r-k\) digits. At each retained depth we compute the full
submonoid on which \(E_k\) acts as a two-sided zero. This produces an exact
``phase-erasure spectrum'' indexed by \(k\).

The algebraic shell is not new. Centralizers of idempotent transformations,
their units and automorphisms, and transformation semigroups preserving the
kernel and cross-section of a retraction have an established theory; Araújo
and Konieczny [1,5] give the relevant framework. Maddox [2] identifies, for an idempotent
\(e\), the set \(\{a:ae=ea=e\}\) as the maximum subsemigroup in which \(e\)
is a two-sided zero. Likewise, the identification of compatible maps with
endomorphisms of regular rooted trees and the use of tree sections are
standard [3,4]. In that context, the direct-product description, count,
decrement law, and compatible-automorphism centralizer below should be read as
elementary explicit specializations, not independent novelty claims. The
candidate priority claim is narrower: the all-nonconstant equal-return family,
its exact separation under residue-representative translations, and the
centralizer-restricted gauge consequence packaged across observation depths.

The main statements appear in Theorem 4.1 and Theorem 5.2. Section 6 records
the reversible baseline and a restricted-gauge residual. Section 7 shows that
the phase tuples arise as sections above actual quotient cycles rather than
only as abstract diagrams. Section 8 states the information-theoretic scope
carefully. In particular, these results establish incompleteness of return
data for lossless reconstruction of phase-resolved systems; they do not by
themselves rule out return-based proofs of a coarser dynamical property.

## 2. Compatible maps and cyclic phase portraits

Fix a prime \(p\) and an integer \(r\ge1\). Put

\[
X_r=\mathbb Z/p^r\mathbb Z.
\]

A map \(A:X_r\to X_r\) is **compatible** if, for every
\(1\le j\le r\),

\[
x\equiv y\pmod {p^j}
\quad\Longrightarrow\quad
A(x)\equiv A(y)\pmod {p^j}.
\]

The compatible maps form a monoid \(\operatorname{Comp}(X_r)\) under
composition. Viewing a residue through its successive base-\(p\) prefixes
identifies this monoid with the endomorphism monoid of the regular rooted
\(p\)-ary tree truncated at depth \(r\) [3]. Write
\(\operatorname{Comp}_0(X_r)\) for its zero-fixing submonoid.

An **\(\ell\)-phase portrait** is a tuple
\(\mathbf A=(A_0,\ldots,A_{\ell-1})\) of compatible maps. Its marked return
at phase \(i\) is the cyclic composition of all \(\ell\) maps beginning at
phase \(i\). Composition order will not matter inside the absorbing families
below because every such cyclic word evaluates to the same retraction.

We compare portraits under two coordinate actions.

1. **Representative translations.** For \(c_i\in X_r\),
   \[
   A_i\longmapsto T_{-c_{i+1}}A_iT_{c_i},
   \qquad T_c(x)=x+c.
   \]
   This is the coordinate change induced by replacing a representative at
   each phase by another representative of the same residue ball.
2. **Full compatible gauge.** For compatible bijections \(h_i\),
   \[
   A_i\longmapsto h_{i+1}^{-1}A_i h_i.
   \]

We also allow cyclic re-pointing of the directed phase cycle. Reflections are
not included.

For \(1\le k\le r\), define the canonical digit retraction

\[
E_k:X_r\to X_r,\qquad E_k(x)=x\bmod p^k,
\]

where the output is the representative in \(\{0,\ldots,p^k-1\}\). Thus
\(E_k^2=E_k\), and \(E_r=\operatorname{id}\).

## 3. The established zero-subsemigroup mechanism

We isolate the standard semigroup fact on which the construction rests.

**Lemma 3.1 (two-sided zero fiber; established).** Let \(M\) be a monoid and
let \(e\in M\) be idempotent. Then

\[
K_e=\{a\in M:ae=ea=e\}
\]

is a submonoid with two-sided zero \(e\). Every cyclic tuple containing one
copy of \(e\) and otherwise consisting of elements of \(K_e\) has every
marked cyclic product equal to \(e\).

**Proof.** If \(a,b\in K_e\), then
\((ab)e=a(be)=ae=e\) and \(e(ab)=(ea)b=eb=e\). Hence \(ab\in K_e\),
and the identity of \(M\) belongs to \(K_e\). Every cyclic product in the
stated tuple contains \(e\), and repeated absorption on its two sides reduces
the product to \(e\). \(\square\)

Maddox [2] proves the stronger contextual statement that this is the maximum
subsemigroup containing \(e\) as a two-sided zero. We therefore make no
novelty claim for Lemma 3.1. The problem addressed next is the exact internal
structure of \(K_{E_k}\) after restricting the ambient full transformation
monoid to compatible rooted-tree endomorphisms.

## 4. The digit-retraction zero-fiber filtration

For \(0\le d\le r\), set

\[
S_d=\sum_{j=1}^{d}p^j,
\qquad S_0=0.
\]

For \(1\le k\le r\), let

\[
K_{E_k}
=\{A\in\operatorname{Comp}(X_r):AE_k=E_kA=E_k\}
\]

and define

\[
H_{p,r}(k)
=p^k\bigl(S_{r-k}-(r-k)\bigr)
=S_r-S_k-p^k(r-k).
\]

**Theorem 4.1 (digit-retraction zero-fiber filtration; explicit specialization).**
For \(1\le k\le r\), the following hold.

1. Every \(A\in K_{E_k}\) has a unique section form
   \[
   A(a+p^ku)=a+p^kB_a(u),
   \qquad 0\le a<p^k,
   \]
   where \(B_a\in\operatorname{Comp}_0(X_{r-k})\).
2. Sectionwise composition gives a monoid isomorphism
   \[
   \boxed{
   K_{E_k}\cong
   \operatorname{Comp}_0(X_{r-k})^{p^k}.
   }
   \]
3. The exact cardinality is
   \[
   \boxed{|K_{E_k}|=p^{H_{p,r}(k)}.}
   \]
4. These submonoids form a strict filtration
   \[
   K_{E_r}=\{\operatorname{id}\}
   \subsetneq K_{E_{r-1}}
   \subsetneq\cdots\subsetneq K_{E_1}.
   \]
5. With \(H_{p,r}(r)=0\), adjacent levels satisfy the exact decrement law
   \[
   \boxed{
   H_{p,r}(k)-H_{p,r}(k+1)
   =p^k(p-1)(r-k)
   }
   \]
   for \(1\le k<r\).

**Proof.** The equation \(E_kA=E_k\) says that \(A\) preserves every residue
class modulo \(p^k\). The equation \(AE_k=E_k\) says that \(A\) fixes every
canonical representative \(a\in\{0,\ldots,p^k-1\}\). Every input has a
unique expression \(a+p^ku\), so the two equations are equivalent to the
displayed section form with \(B_a(0)=0\). Compatibility of \(A\) is equivalent
to compatibility of each \(B_a\). Uniqueness is immediate from uniqueness of
the decomposition of the input. If \(A\) corresponds to \((B_a)_a\) and
\(C\) corresponds to \((D_a)_a\), then \(AC\) corresponds to
\((B_aD_a)_a\). This proves the monoid isomorphism.

A compatible map \(B:X_d\to X_d\) is specified one output digit at a time.
At output depth \(j\), there are \(p^{j+1}\) possible input prefixes and one
base-\(p\) digit may be assigned to each. Requiring \(B(0)=0\) fixes one
assignment at every depth. Hence

\[
|\operatorname{Comp}_0(X_d)|
=\prod_{j=0}^{d-1}p^{p^{j+1}-1}
=p^{S_d-d}.
\]

The \(p^k\) sections are independent, proving
\(|K_{E_k}|=p^{p^k(S_{r-k}-(r-k))}\).

If \(A\in K_{E_{k+1}}\), then \(A\) preserves residue classes modulo
\(p^{k+1}\) and fixes their canonical representatives. It therefore has the
corresponding two properties modulo \(p^k\), so
\(K_{E_{k+1}}\subseteq K_{E_k}\). Also \(K_{E_r}=\{\operatorname{id}\}\).
For \(d=r-k\), the identities

\[
S_d=p^d+S_{d-1},
\qquad
(p-1)S_{d-1}=p^d-p
\]

give

\[
p^k(S_d-d)-p^{k+1}(S_{d-1}-(d-1))
=p^k(p-1)d.
\]

This is positive for \(k<r\), proving both the decrement formula and the
strictness of every inclusion. \(\square\)

The decrement has a direct information interpretation. Retaining one more
digit removes exactly \(p^k(p-1)(r-k)\) base-\(p\) digits of freedom from the
two-sided zero fiber. Thus the filtration records not only that phase
information is lost, but exactly how the loss changes at every observation
scale.

## 5. Large equal-return fibers

**Theorem 5.1 (exact translation-separated return fiber).** Let
\(1\le k<r\) and \(\ell\ge2\). Normalize an \(\ell\)-phase portrait by setting
\(A_{\ell-1}=E_k\) and choosing

\[
A_0,\ldots,A_{\ell-2}
\in K_{E_k}\setminus\{E_k\}.
\]

Then:

1. every phase map is nonconstant;
2. every marked cyclic return is the same nonconstant map \(E_k\); and
3. the resulting
   \[
   \boxed{
   (p^{H_{p,r}(k)}-1)^{\ell-1}
   }
   \]
   portraits are pairwise inequivalent under representative translations and
   cyclic re-pointing.

**Proof.** Every member of \(K_{E_k}\) fixes the \(p^k\) canonical
representatives. If its image has exactly \(p^k\) points, it must send every
point to its representative and therefore equals \(E_k\). Consequently every
chosen member of \(K_{E_k}\setminus\{E_k\}\) has image larger than \(p^k\)
and is nonconstant. Lemma 3.1 makes every marked return equal to \(E_k\).

It remains to prove separation. Suppose two normalized portraits are related
by representative translations and a cyclic re-pointing. Pre- and
post-composition by bijections preserves image size. The unique edge of image
size \(p^k\) must therefore align with the unique \(E_k\) edge, fixing the
cyclic alignment. Write the remaining translation relation as

\[
C_i=T_{-c_{i+1}}A_iT_{c_i}.
\]

Because every \(A_i\) and \(C_i\) fixes zero, evaluation at zero gives
\(c_{i+1}=A_i(c_i)\). At the \(E_k\) edge this places \(c_0\) among the
canonical representatives; write \(c_0=a\) with \(0\le a<p^k\). All members
of \(K_{E_k}\) fix these representatives, so every \(c_i=a\). The aligned
retraction edge then requires

\[
T_{-a}E_kT_a=E_k.
\]

If \(0<a<p^k\), evaluation at \(p^k-a\) gives \(p^r-a\) on the left and
\(p^k-a\) on the right, which are distinct because \(k<r\). Hence \(a=0\),
all translations are trivial, and the two normalized tuples agree
componentwise. The cardinality follows from Theorem 4.1. \(\square\)

The preceding result is exact for the translation gauge. We next retain a
large lower bound under the full compatible gauge by computing the relevant
centralizer rather than dividing by all tree automorphisms.

Let \(G_{p,j}\) denote the group of compatible bijections of \(X_j\), and put

\[
N_j=1+p+\cdots+p^{j-1}=\frac{p^j-1}{p-1}.
\]

There is one independent permutation of \(p\) children at every internal
vertex, so

\[
|G_{p,j}|=(p!)^{N_j}.
\]

Let

\[
C_{p,r}(k)=\{h\in G_{p,r}:hE_k=E_kh\}.
\]

**Theorem 5.2 (centralizer-aware full-gauge lower bound).** Put \(d=r-k\).
The centralizer of \(E_k\) has the decomposition and exact order

\[
C_{p,r}(k)
\cong H_d^{p^k}\rtimes G_{p,k},
\]

\[
\boxed{
|C_{p,r}(k)|
=|G_{p,k}|\left(\frac{|G_{p,d}|}{p^d}\right)^{p^k}
=\frac{|G_{p,r}|}{p^{dp^k}},
}
\]

where \(H_d\) is the stabilizer of zero in \(G_{p,d}\). The family in
Theorem 5.1 meets at least

\[
\boxed{
\left\lceil
\frac{(p^{H_{p,r}(k)}-1)^{\ell-1}}
{|C_{p,r}(k)|^\ell}
\right\rceil
}
\]

classes under arbitrary compatible phase coordinates and cyclic re-pointing.

**Proof.** A compatible bijection commuting with \(E_k\) has a unique form

\[
h(a+p^ku)=\phi(a)+p^kH_a(u),
\]

where \(\phi\in G_{p,k}\) and each \(H_a\in G_{p,d}\) fixes zero. Conversely,
every such choice defines a compatible bijection commuting with \(E_k\). The
group \(G_{p,d}\) acts transitively on the \(p^d\) leaves, so
\(|H_d|=|G_{p,d}|/p^d\). The rooted-tree decomposition
\(|G_{p,r}|=|G_{p,k}||G_{p,d}|^{p^k}\) gives the second expression.

Suppose a phasewise gauge sends one normalized member of Theorem 5.1 to
another. At every marked phase, the return \(E_k\) is conjugated to \(E_k\),
so every phase coordinate belongs to \(C_{p,r}(k)\). The unique
image-size-\(p^k\) edge fixes the cyclic alignment. Thus one full-gauge orbit
meets the normalized family in at most \(|C_{p,r}(k)|^\ell\) points, and the
orbit-counting bound follows. \(\square\)

This improves the naive denominator \(\ell|G_{p,r}|^\ell\): return conjugacy
restricts every phase coordinate to the exact centralizer, and the
distinguished retraction removes the extra cyclic factor. The bound is not an
exact orbit classification.

It is also genuinely growing. With \(L=\log_p(p!)\),

\[
\log_p\frac{|K_{E_k}|}{|C_{p,r}(k)|}
=p^kN_d(p-L)-N_kL\ge1,
\]

because \(L\le p-1\), \(N_d\ge1\), and

\[
p^kN_d-(p-1)N_k\ge p^k-(p-1)N_k=1.
\]

Hence
\(|K_{E_k}|-1>|C_{p,r}(k)|\), so the lower bound grows exponentially in
\(\ell\) for every fixed valid \(p,r,k\). For fixed \(p,k,\ell\) and
\(r\to\infty\), its logarithm has positive leading coefficient whenever

\[
(\ell-1)p\log p>\ell\log(p!).
\]

## 6. Reversible baselines

The noninvertible result should be read against two reversible facts.

**Proposition 6.1 (standard full-gauge holonomy).** If every phase map
\(A_i\) is a compatible bijection, then, under full compatible gauge, the
portrait is classified by the conjugacy class of one marked return.

**Proof.** Choose \(h_0\), and recursively choose
\(h_{i+1}=A_i h_i\) for \(0\le i<\ell-1\). In the transformed portrait the
first \(\ell-1\) edges are identities, while the last edge is a conjugate of
the return product. Conversely, gauge-equivalent portraits have conjugate
returns. \(\square\)

Thus the large full-gauge fibers in Theorem 5.2 are a specifically singular
phenomenon. Under the smaller translation gauge, invertible systems may still
have large residual fibers.

**Proposition 6.2 (restricted-gauge reversible residual).** Let \(H_r\) be
the stabilizer of zero in \(G_{p,r}\). Choose
\(A_0,\ldots,A_{\ell-2}\in H_r\) freely and set

\[
A_{\ell-1}=(A_{\ell-2}\cdots A_0)^{-1}.
\]

Every marked return is the identity, and the family meets at least

\[
\left\lceil
\frac{|H_r|^{\ell-1}}{\ell p^r}
\right\rceil,
\qquad
|H_r|=\frac{|G_{p,r}|}{p^r},
\]

representative-translation-and-rotation classes.

**Proof.** All cyclic products are identities because the maps are
invertible. If a translated target also fixes zero, the equations
\(c_{i+1}=A_i(c_i)\) show that \(c_0\) determines every translation
parameter. There are at most \(p^r\) initial values and \(\ell\) cyclic
alignments. \(\square\)

Proposition 6.2 is coordinate-relative; Proposition 6.1 shows that this
residual disappears under full compatible gauge. Theorem 5.2 is therefore
the relevant persistence statement for noninvertible phase erasure.

## 7. Realization above quotient cycles

The phase portraits above occur as genuine rooted-tree sections of a single
compatible map.

**Proposition 7.1 (section realization).** Let
\(q:X_n\to X_n\) be compatible and suppose that it has an \(\ell\)-cycle
\(x_0,\ldots,x_{\ell-1}\). Every compatible phase tuple
\((A_0,\ldots,A_{\ell-1})\) on \(X_r\) occurs as the depth-\(r\) section tuple
of a compatible lift \(F:X_{n+r}\to X_{n+r}\).

**Proof.** For every \(a\in X_n\), choose a compatible map
\(A_a:X_r\to X_r\), prescribing \(A_{x_i}=A_i\) on the cycle. Define

\[
F(a+p^nt)=q(a)+p^nA_a(t)\pmod {p^{n+r}}.
\]

Congruences of depth at most \(n\) are preserved by \(q\). Deeper
congruences lie in one residue ball and are preserved by its section \(A_a\).
Thus \(F\) is compatible and has the prescribed sections. \(\square\)

This proposition is conditional on an actual quotient cycle; it does not
assert that every abstract length is realizable for every chosen quotient.
For example, adding one modulo \(p^n\) supplies concrete cycles of length
\(p^n\).

## 8. Information consequence and strict scope

Theorem 5.1 immediately gives a lossless reconstruction bound. Even when all
marked returns \(E_k\) are supplied as side information, any fixed-length, or
more generally prefix-free, binary encoding that reconstructs the phase
portrait modulo representative translations and cyclic re-pointing needs, in
the worst case, at least

\[
\left\lceil
(\ell-1)\log_2(p^{H_{p,r}(k)}-1)
\right\rceil
\]

additional bits.

This statement has deliberately narrow quantifiers. It concerns lossless
reconstruction of phase-resolved structure under a fixed-length or
prefix-free code. Unrestricted variable-length codewords do not satisfy the
displayed ceiling bound. The result is **not** a lower bound for any of the
following:

- deciding an arbitrary coarser property;
- an interactive proof with access to the original phase maps;
- a randomized fingerprint that permits error;
- an analytic or algebraic subclass much smaller than all compatible maps;
- a certificate enriched by phase data, derivatives, orbit spans, or another
  property-specific statistic.

In particular, identical return maps do not imply that return-map arguments
cannot establish termination, recurrence, minimality, or another coarse
property under additional hypotheses. A sound impossibility theorem for such
a property would need to exhibit two systems in the same observed fiber with
different values of that property, or otherwise prove that the property does
not factor through the observation.

The result may inform the design of arithmetic-dynamics certificates: a
return-only observation requires a theorem showing that the intended property
survives phase erasure. But no such Collatz-specific impossibility or
completeness theorem is proved here. This manuscript is not a Collatz proof,
not a disproof, and not a claim that return-map methods cannot contribute to
that problem.

## 9. Prior-art and priority boundary

The following boundaries are part of the theorem statement, not merely
bibliographic caveats.

- Araújo and Konieczny [1,5] study transformations preserving an equivalence
  relation and a cross-section, together with units and automorphisms of the
  resulting idempotent centralizers. We do not claim the general
  idempotent-centralizer theory or its group-of-units framework.
- Maddox [2] establishes the maximum two-sided-zero subsemigroup associated
  with an idempotent. We do not claim Lemma 3.1.
- Grigorchuk and Savchuk [3] develop the correspondence among solenoid maps,
  rooted-tree endomorphisms, automata, and \(p\)-adic compatible maps. We do
  not claim the compatible-map/tree dictionary or section language.
- Ahmed and Savchuk [4] study rooted-tree endomorphisms induced by
  polynomials and their sections. We do not claim the general theory of
  polynomial or finite-state sections.

The decomposition, enumeration, decrement, and centralizer formula are
elementary specializations of these established tools and are not asserted as
independent novelties. The candidate priority claim is limited to the
conjunction of:

1. the explicit digit-retraction zero-fiber specialization and its exact
   multiscale count;
2. the all-nonconstant equal-return family with exact separation under
   representative translations;
3. the centralizer-restricted full-gauge orbit consequence; and
4. their interpretation as a resolution-indexed phase-erasure spectrum.

Searches in transformation semigroups, rooted-tree endomorphisms, automaton
maps, \(p\)-adic dynamics, singular wreath products, and cyclic-product
classification found the standard ingredients but no source stating this
combined spectrum and return-fiber result. A negative literature search is
not proof of novelty. Publication should wait for a specialist in finite
transformation semigroups or self-similar dynamics to assess whether the main
theorem is an unstated routine corollary of a more general result.

## 10. Reproducibility and finite witness

The accompanying repository contains dependency-free finite checks. In the
repository root, run

```text
python verification/check_phase_fiber.py
python verification/check_spectrum_recursive.py
python verification/check_repository.py
```

The phase checker exhaustively verifies the compatible-map and zero-fiber
counts at the smallest nontrivial sizes, all retained depths for
\((p,r)=(2,3)\), the decrement profile

\[
(k,H_{2,3}(k),|K_{E_k}|)
= (1,8,256),(2,4,16),(3,0,1),
\]

translation/rotation separation for the enumerated families, and the exact
14 full-gauge classes in the smallest 27-member family.  The second checker
constructs the same compatible maps independently by recursive rooted-tree
sections.  These computations are regression tests for definitions,
composition order, gauge indexing, and implementation agreement; they are not
a proof of the general theorem.

## 11. Open problems

1. Determine the exact number of full-gauge orbits in the family of
   Theorem 5.1, not only the centralizer-based lower bound.
2. Extend the filtration to nonuniform rooted trees and to retractions whose
   image is a compatible subtree other than the canonical depth-\(k\)
   cross-section.
3. Classify coarse dynamical properties that factor through all marked return
   products despite the phase-erasure fibers.
4. Quantify the spectrum inside smaller arithmetic classes, especially
   polynomial, rational, analytic, finite-state, or bounded-activity maps.
5. Determine whether an existing general theorem in transformation-semigroup
   theory subsumes the direct-product filtration and orbit estimates stated
   here.

## AI-assistance disclosure

This candidate manuscript was developed with substantial assistance from
OpenAI Codex. The system assisted with conjecture generation, symbolic
algebra checks, literature searching, proof criticism, finite exhaustive
test design, and drafting. The named human author must independently verify
every proof and citation, decide whether the priority claim is supportable,
and accept responsibility for the submitted text. AI systems are not listed
as authors. Repository history and machine-checkable finite regressions are
provided to make that assistance auditable.

## References

1. J. Araújo and J. Konieczny, “Semigroups of transformations preserving an
   equivalence relation and a cross-section,” 2004.
   [doi:10.1081/AGB-120029913](https://doi.org/10.1081/AGB-120029913).
2. J. Maddox, “Semigroups uniquely determined by one-sided identity and zero
   sets,” arXiv:2410.23473.
   [arXiv:2410.23473](https://arxiv.org/abs/2410.23473).
3. R. Grigorchuk and D. Savchuk, “Solenoid Maps, Automatic Sequences, Van Der
   Put Series, and Mealy-Moore Automata,” arXiv:2006.02316.
   [arXiv:2006.02316](https://arxiv.org/abs/2006.02316).
4. S. Ahmed and D. Savchuk, “Endomorphisms of regular rooted trees induced by
   polynomials,” arXiv:1711.06735.
   [arXiv:1711.06735](https://arxiv.org/abs/1711.06735).
5. J. Araújo and J. Konieczny, “Automorphism groups of centralizers of
   idempotents,” *Journal of Algebra* 269(1), 227–239 (2003).
   [doi:10.1016/S0021-8693(03)00499-X](https://doi.org/10.1016/S0021-8693(03)00499-X).
