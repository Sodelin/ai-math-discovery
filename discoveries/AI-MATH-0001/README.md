# AI-MATH-0001: The phase-erasure spectrum

**Status:** `candidate`  
**Area:** finite dynamics, p-adic dynamics, rooted-tree endomorphisms, transformation monoids  
**Opened:** 2026-08-30  
**Origin:** AI-selected after three blind searches and three prior-art collisions

## One-sentence claim

For every retained depth \(1\le k<r\), the truncation return \(E_k\) has an
exact compatible rooted-tree identity fiber of size \(p^{H_{p,r}(k)}\), and
that fiber yields explicitly counted all-nonconstant phase portraits with the
same marked returns even after arbitrary compatible coordinate changes.

## Why this matters

A return map samples a system once per circuit. It is often treated as the complete local object near a cycle. That is safe for invertible phase maps if arbitrary compatible coordinates are allowed: the return conjugacy class is ordinary holonomy and classifies the phase system.

The theorem locates the failure boundary and quantifies it at every resolution.
Noninvertible phase maps can occupy exponentially many inequivalent classes
that every marked return map erases.  The hidden exponent has an exact decrement
when one more digit is retained.  The smallest displayed pair already has the
same returns but nonisomorphic functional graphs.

For proof and verification systems, the design lesson is precise:

- return data alone cannot reconstruct phase-local or transient structure in the noninvertible regime;
- an exact lossless record must retain phase sections or exploit extra structure;
- for bounded-degree polynomial dynamics, known section formulas make that extra data compact.

This is **not** a claim that return maps cannot decide a particular coarse property such as termination. It is a theorem about lossless phase reconstruction under stated equivalence relations.

## The result at a glance

Put, for \(1\le k<r\),

\[
X_r=\mathbb Z/p^r\mathbb Z,\qquad
E_k(x)=x\bmod p^k,
\]

and let \(K_{E_k}\) contain the compatible maps satisfying
\(AE_k=E_kA=E_k\).  With \(d=r-k\) and
\(S_d=\sum_{j=1}^d p^j\), there is a monoid isomorphism

\[
K_{E_k}\cong \operatorname{Comp}_0(X_d)^{p^k},
\qquad
|K_{E_k}|=p^{H_{p,r}(k)},
\qquad
H_{p,r}(k)=p^k(S_d-d).
\]

For an \(\ell\)-phase cycle, fix one phase map to be \(E_k\) and choose every
other map from \(K_{E_k}\setminus\{E_k\}\). Then:

- every phase map is nonconstant;
- every cyclically marked return map equals the same nonconstant map \(E_k\);
- all
  \[
  \boxed{\left(p^{H_{p,r}(k)}-1\right)^{\ell-1}}
  \]
  portraits are inequivalent under the translations induced by changing residue representatives, even after cyclic re-pointing.

These identity fibers form a strict filtration ending in the identity, with

\[
H_{p,r}(k)-H_{p,r}(k+1)=p^k(p-1)(r-k).
\]

The phenomenon is not merely a translation-coordinate artifact. If
\(C_{p,r}(k)\) is the centralizer of \(E_k\) in the full compatible-bijection
group, the normalized family meets at least

\[
\boxed{
\left\lceil
\frac{\left(p^{H_{p,r}(k)}-1\right)^{\ell-1}}
{|C_{p,r}(k)|^\ell}
\right\rceil
}
\]

full-gauge classes, where \(d=r-k\), \(N_j=(p^j-1)/(p-1)\), and

\[
|C_{p,r}(k)|
=(p!)^{N_k}\left(\frac{(p!)^{N_d}}{p^d}\right)^{p^k}.
\]

It grows exponentially with \(\ell\) for every valid \(p,r,k\), and remains
exponential in \(p^r\) in the depth-asymptotic regimes stated in the theorem.

## A concrete mod-8 witness

Consider a parity-swapping base cycle and write a map on \(\mathbb Z/8\mathbb Z\) as its output list on \(0,1,\ldots,7\):

\[
f=[1,0,3,2,5,0,7,2],\qquad
g=[1,0,3,2,5,0,3,2].
\]

Both marked two-step return sections are

\[
E=[0,1,0,1]
\]

on \(\mathbb Z/4\mathbb Z\). Yet their functional graphs are not isomorphic:

- \(f\) has two 2-cycles, each fed by a tail of length two;
- \(g\) has two 2-cycles, one fed by a length-two tail and the other by two leaves.

The checker reconstructs this example rather than trusting the lists.

## Claim map

| ID | Claim | Audit state |
|---|---|---|
| PEF-001 | Absorbing-Retraction Principle | proved; elementary monoid lemma |
| PEF-002 | Exact p-adic equal-return family and translation-gauge separation | proved; independently audited |
| PEF-003 | Full compatible-gauge lower bound and positive asymptotic regimes | proved; independently audited |
| PEF-004 | Reversible full-gauge completeness and restricted-gauge residual count | proved; reversible baseline is standard |
| PEF-005 | Every constructed portrait is realizable above an existing compatible quotient cycle | proved; finite construction checked |
| PEF-006 | Bounded-degree polynomial phase sections admit short finite Hasse profiles | checked; known corollary, not claimed new |
| PEF-007 | Exact multiscale identity-fiber decomposition, filtration, decrement law, and centralizer-aware return-family bound | proved; three blind AI audits and exhaustive finite regression checks; external review open |

See the [complete theorem and proof](THEOREM.md), [prior-art boundary](PRIOR_ART.md), [hostile audit](AUDIT.md), and [checker](../../verification/check_phase_fiber.py).

## Honest novelty statement

Idempotent centralizers, their units, zero subsemigroups, rooted-tree sections,
return maps, wreath-product holonomy, and polynomial section formulas are
established mathematics. The decomposition, enumeration, decrement law, and
compatible-automorphism centralizer here are elementary explicit
specializations, not independent novelty claims. The candidate contribution
is narrower: the equal-**nonconstant**-return construction, exact separation
under residue-representative translations, and its centralizer-restricted
full-gauge consequence across the digit-retraction filtration.

A targeted search found no source stating that combined theorem. That is evidence for external review, not proof of priority.
