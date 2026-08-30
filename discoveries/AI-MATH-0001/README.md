# AI-MATH-0001: Return maps can erase exponential phase information

**Status:** `candidate`  
**Area:** finite dynamics, p-adic dynamics, rooted-tree endomorphisms, transformation monoids  
**Opened:** 2026-08-30  
**Origin:** AI-selected after three blind searches and three prior-art collisions

## One-sentence claim

Above a finite compatible cycle, one fixed nonconstant return map can have an explicitly constructed, exponentially large family of inequivalent phase-resolved dynamical systems—even when every phase map is nonconstant and even after quotienting by broad compatible coordinate changes.

## Why this matters

A return map samples a system once per circuit. It is often treated as the complete local object near a cycle. That is safe for invertible phase maps if arbitrary compatible coordinates are allowed: the return conjugacy class is ordinary holonomy and classifies the phase system.

The theorem locates the failure boundary. Noninvertible phase maps can carry an exponential amount of information that every marked return map erases. The smallest displayed pair already has the same returns but nonisomorphic functional graphs.

For proof and verification systems, the design lesson is precise:

- return data alone cannot reconstruct phase-local or transient structure in the noninvertible regime;
- an exact lossless record must retain phase sections or exploit extra structure;
- for bounded-degree polynomial dynamics, known section formulas make that extra data compact.

This is **not** a claim that return maps cannot decide a particular coarse property such as termination. It is a theorem about lossless phase reconstruction under stated equivalence relations.

## The result at a glance

Put

\[
X_r=\mathbb Z/p^r\mathbb Z,\qquad
S_r=\sum_{j=1}^{r}p^j,
\]

and let \(E(x)=x\bmod p\) be the low-digit projection. There is a monoid \(K_E\) of compatible maps satisfying \(AE=EA=E\), with exact size

\[
|K_E|=p^{S_r-pr}.
\]

For an \(\ell\)-phase cycle, fix one phase map to be \(E\) and choose every other map from \(K_E\setminus\{E\}\). Then:

- every phase map is nonconstant;
- every cyclically marked return map equals the same nonconstant map \(E\);
- all
  \[
  \boxed{\left(p^{S_r-pr}-1\right)^{\ell-1}}
  \]
  portraits are inequivalent under the translations induced by changing residue representatives, even after cyclic re-pointing.

The phenomenon is not merely a translation-coordinate artifact. If \(G_{p,r}\) is the full group of compatible bijections of \(X_r\), the family meets at least

\[
\boxed{
\left\lceil
\frac{\left(p^{S_r-pr}-1\right)^{\ell-1}}
{\ell\,|G_{p,r}|^\ell}
\right\rceil
}
\]

full-gauge classes, where

\[
|G_{p,r}|=(p!)^{(p^r-1)/(p-1)}.
\]

This remains exponentially large in \(p^r\) for realizable cycles such as \(\ell=4\) when \(p=2\), and \(\ell=p\) when \(p\ge3\).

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

See the [complete theorem and proof](THEOREM.md), [prior-art boundary](PRIOR_ART.md), [hostile audit](AUDIT.md), and [checker](../../verification/check_phase_fiber.py).

## Honest novelty statement

Rooted-tree sections, return maps, wreath-product holonomy, and polynomial section formulas are established mathematics. The candidate contribution is narrower: the explicit equal-**nonconstant**-return construction, its exact p-adic count, its separation under representative translations, its surviving lower bound under full compatible gauge, and the resulting reversible/irreversible information boundary.

A targeted search found no source stating that combined theorem. That is evidence for external review, not proof of priority.
