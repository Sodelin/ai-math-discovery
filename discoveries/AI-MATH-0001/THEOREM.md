# The phase-erasure theorem

This document distinguishes new candidate claims from standard baselines and known corollaries.

## 1. Compatible maps and phase portraits

Fix a prime \(p\) and \(r\ge1\). Write

\[
X_r=\mathbb Z/p^r\mathbb Z.
\]

A map \(A:X_r\to X_r\) is **compatible** when, for every \(1\le k\le r\),

\[
x\equiv y\pmod {p^k}
\quad\Longrightarrow\quad
A(x)\equiv A(y)\pmod {p^k}.
\]

Equivalently, it is an endomorphism of the finite rooted \(p\)-ary tree of depth \(r\).

An \(\ell\)-phase portrait is a tuple

\[
\mathbf A=(A_0,\ldots,A_{\ell-1})
\]

of compatible maps, where \(A_i\) takes phase \(i\) to phase \(i+1\) modulo \(\ell\). Its return at phase \(i\) is the cyclic composition of all \(\ell\) maps, beginning with \(A_i\).

Two coordinate actions will be used.

1. **Representative translations.** For \(c_i\in X_r\),
   \[
   A_i\longmapsto T_{-c_{i+1}}\circ A_i\circ T_{c_i},
   \qquad T_c(x)=x+c.
   \]
   These are exactly the coordinate changes caused by replacing a residue representative \(x_i\) by \(x_i+p^n c_i\).
2. **Full compatible gauge.** For compatible bijections \(h_i\),
   \[
   A_i\longmapsto h_{i+1}^{-1}\circ A_i\circ h_i.
   \]

We also identify cyclic re-pointings of the phase index. No reflection is allowed: the underlying cycle is directed.

## 2. Standard reversible baseline

**Proposition PEF-004a (standard holonomy completeness).** If every \(A_i\) is a compatible bijection, then under full compatible gauge the portrait is classified by the conjugacy class of one return map.

**Proof.** Choose \(h_0\), then recursively put \(h_{i+1}=A_i h_i\) for \(0\le i<\ell-1\). The first \(\ell-1\) transformed edges become identities. The last becomes a conjugate of the return product. Conversely, gauge-equivalent portraits have conjugate returns. \(\square\)

This is the usual local-system or wreath-product holonomy argument and is not claimed as new.

## 3. The known zero fiber of an idempotent

**Lemma PEF-001 (standard zero-fiber lemma).** Let \(M\) be an endomorphism
monoid and let \(e\in M\) be idempotent. Define

\[
K_e=\{a\in M:ae=ea=e\}.
\]

Then \(K_e\) is a monoid with \(e\) as a two-sided zero. Any cyclic portrait with one edge equal to \(e\) and every other edge in \(K_e\) has every marked return equal to \(e\).

**Proof.** If \(a,b\in K_e\), then \((ab)e=a(be)=ae=e\) and \(e(ab)=(ea)b=eb=e\), so \(ab\in K_e\). Every cyclic product contains \(e\); all factors on either side absorb into \(e\). \(\square\)

This is the maximum subsemigroup of \(M\) in which \(e\) is a two-sided
zero, a fact covered by the general theory of one-sided identity and zero sets.
It is not claimed as new.  The compatible rooted-tree identity fiber, its
exact filtration, and the return-product consequences below are the candidate
contribution.

## 4. Exact p-adic phase erasure

Assume \(r\ge2\). Let

\[
E:X_r\to X_r,\qquad E(x)=x\bmod p,
\]

where the result is represented by \(0,\ldots,p-1\). Put

\[
S_r=\sum_{j=1}^{r}p^j,
\qquad
K_E=\{A\text{ compatible}:AE=EA=E\}.
\]

**Theorem PEF-002 (equal-return phase fiber).**

1. Every \(A\in K_E\) has a unique form
   \[
   A(a+pu)=a+pB_a(u),
   \]
   where \(0\le a<p\) and each \(B_a:X_{r-1}\to X_{r-1}\) is compatible and fixes zero.
2. The exact cardinality is
   \[
   |K_E|=p^{S_r-pr}.
   \]
3. For any \(\ell\ge2\), fix \(A_{\ell-1}=E\) and choose
   \[
   A_0,\ldots,A_{\ell-2}\in K_E\setminus\{E\}.
   \]
   Every phase map is nonconstant and every marked return equals the same nonconstant map \(E\).
4. The resulting
   \[
   \boxed{\left(p^{S_r-pr}-1\right)^{\ell-1}}
   \]
   portraits are pairwise inequivalent under representative translations and cyclic re-pointing.

### Proof

The equations \(EA=E\) and \(AE=E\) say respectively that \(A\) preserves the low digit and fixes each one-digit representative. Therefore

\[
A(a+pu)=a+pB_a(u)
\]

with \(B_a(0)=0\); compatibility of \(A\) is equivalent to compatibility of each \(B_a\).

A compatible map \(B:X_{r-1}\to X_{r-1}\) is specified digitwise. Its \(j\)-th output digit can be any function of the first \(j+1\) input digits. Requiring \(B(0)=0\) fixes one value at every output digit, so the number of choices is

\[
\prod_{j=0}^{r-2}p^{p^{j+1}-1}
=p^{S_{r-1}-(r-1)}.
\]

The \(p\) maps \(B_a\) are independent. Hence

\[
|K_E|
=p^{p(S_{r-1}-(r-1))}
=p^{S_r-pr}.
\]

The map \(E\) is the only member of \(K_E\) with image size \(p\); every other member has larger image and is therefore nonconstant. Lemma PEF-001 gives every return as \(E\).

It remains to prove separation. Suppose two normalized portraits in the displayed family are related by representative translations and a cyclic re-pointing. Pre- and post-composition by bijections preserves image size, so the unique image-size-\(p\) edge must align with the unique \(E\) edge.

Write the translation relation as

\[
C_i=T_{-c_{i+1}}A_iT_{c_i}.
\]

Every \(A_i\) and \(C_i\) fixes zero, so evaluation at zero gives

\[
c_{i+1}=A_i(c_i).
\]

At the \(E\) edge this implies \(c_0=E(c_{\ell-1})\), so \(c_0\) is a one-digit value \(a\). Every member of \(K_E\) fixes such values, hence all \(c_i=a\). The aligned \(E\) edge now requires

\[
T_{-a}ET_a=E.
\]

For \(r\ge2\) this forces \(a=0\): if \(1\le a<p\), evaluate at \(p-a\). Consequently every \(c_i=0\), and the two tuples agree componentwise. \(\square\)

**Lossless-description corollary.** Any fixed-length, or more generally
prefix-free, binary encoding that reconstructs the phase portrait modulo
representative translations and cyclic re-pointing, even when all marked
returns \(E\) are supplied as side information, needs in the worst case at
least

\[
\left\lceil
(\ell-1)\log_2\left(p^{S_r-pr}-1\right)
\right\rceil
\]

additional bits.

This is not a lower bound for deciding an arbitrary coarser property, for interactive proofs, or for randomized fingerprints with error.

## 4.1 The multiscale phase-erasure spectrum

The one-digit projection is the first member of a full hierarchy.  For

\[
1\le k<r,
\qquad
E_k(x)=x\bmod p^k,
\qquad
d=r-k,
\]

put

\[
K_{E_k}=\{A\text{ compatible}:AE_k=E_kA=E_k\}
\]

and define the hidden-information exponent

\[
H_{p,r}(k)=p^k(S_d-d),
\qquad
S_d=\sum_{j=1}^{d}p^j,
\qquad
H_{p,r}(k)=S_r-S_k-p^k(r-k).
\tag{19}
\]

**Theorem PEF-007 (multiscale phase-erasure spectrum).**

1. Every \(A\in K_{E_k}\) has a unique form
   \[
   A(a+p^ku)=a+p^kB_a(u),
   \qquad 0\le a<p^k,
   \]
   where every \(B_a:X_d\to X_d\) is compatible and fixes zero.
   Consequently there is a monoid isomorphism
   \[
   K_{E_k}\cong \operatorname{Comp}_0(X_d)^{p^k},
   \]
   where \(\operatorname{Comp}_0(X_d)\) is the monoid of compatible maps
   fixing the distinguished zero leaf.
2. The exact cardinality is
   \[
   \boxed{|K_{E_k}|=p^{H_{p,r}(k)}}.
   \tag{20}
   \]
3. For an \(\ell\)-phase portrait, fix one edge to be \(E_k\) and choose
   every other edge from \(K_{E_k}\setminus\{E_k\}\).  Every edge is
   nonconstant, every marked cyclic return is the same nonconstant map
   \(E_k\), and all
   \[
   \boxed{(p^{H_{p,r}(k)}-1)^{\ell-1}}
   \tag{21}
   \]
   portraits are pairwise inequivalent under representative translations and
   cyclic re-pointing.
4. The zero subsemigroups form a strict filtration
   \[
   K_{E_r}=\{\operatorname{id}\}
   \subsetneq K_{E_{r-1}}
   \subsetneq\cdots\subsetneq K_{E_1}.
   \]
5. With \(H_{p,r}(r)=0\), successive retained depths obey the exact decrement
   law
   \[
   \boxed{
   H_{p,r}(k)-H_{p,r}(k+1)
   =p^k(p-1)(r-k).
   }
   \tag{22}
   \]

**Proof.** The equations \(E_kA=E_k\) and \(AE_k=E_k\) respectively say
that \(A\) preserves every residue modulo \(p^k\) and fixes every canonical
representative \(0,\ldots,p^k-1\).  This is equivalent to the displayed
section form with \(B_a(0)=0\).

A compatible zero-fixing map on \(X_d\) has

\[
p^{\sum_{j=1}^{d}(p^j-1)}=p^{S_d-d}
\]

choices.  The \(p^k\) sections are independent, proving (20).  The map
\(E_k\) is the unique member with image size \(p^k\): every member fixes all
\(p^k\) representatives, and equality of image size forces every point to map
to its representative.  Thus all other selected edges have larger image and
are nonconstant.  The known zero-subsemigroup property of \(K_{E_k}\) makes
every cyclic return equal to \(E_k\).

For translation separation, image size first aligns the unique \(E_k\) edge.
If

\[
C_i=T_{-c_{i+1}}A_iT_{c_i},
\]

evaluation at zero gives \(c_{i+1}=A_i(c_i)\).  At the \(E_k\) edge this
puts \(c_0\) among the canonical representatives.  Every member of
\(K_{E_k}\) fixes those representatives, so all \(c_i\) equal one value
\(a\).  The aligned edge requires \(T_{-a}E_kT_a=E_k\).  If
\(0<a<p^k\), evaluation at \(p^k-a\) gives respectively \(p^r-a\) and
\(p^k-a\), which differ because \(k<r\).  Hence \(a=0\), and the normalized
tuples agree componentwise.  This proves (21).

If \(A\in K_{E_{k+1}}\), then it fixes the canonical representatives modulo
\(p^{k+1}\) and preserves residues modulo \(p^{k+1}\); it therefore has the
corresponding two properties modulo \(p^k\), proving the inclusions.  Their
strictness follows from the positive cardinality decrement below, and
\(K_{E_r}=\{\operatorname{id}\}\).

Finally, with \(d=r-k\), use

\[
S_d=p^d+S_{d-1},
\qquad
(p-1)S_{d-1}=p^d-p
\]

to subtract \(p^{k+1}(S_{d-1}-(d-1))\) from
\(p^k(S_d-d)\).  The result is (22). \(\square\)

**Multiscale lossless-description corollary.** Even when all marked returns
\(E_k\) are supplied as side information, any fixed-length or prefix-free
binary encoding that reconstructs the phase portrait modulo representative
translations and cyclic re-pointing requires in the worst case at least

\[
\left\lceil
(\ell-1)\log_2(p^{H_{p,r}(k)}-1)
\right\rceil
\]

additional bits.

**Multiscale full-gauge corollary.** Put

\[
N_j=1+p+\cdots+p^{j-1},
\qquad
|G_{p,j}|=(p!)^{N_j},
\]

and let \(C_{p,r}(k)\) be the centralizer of \(E_k\) in \(G_{p,r}\).
If \(H_d\) is the stabilizer of zero in \(G_{p,d}\), then

\[
C_{p,r}(k)\cong H_d^{p^k}\rtimes G_{p,k},
\qquad
|C_{p,r}(k)|
=|G_{p,k}|\left(\frac{|G_{p,d}|}{p^d}\right)^{p^k}
=\frac{|G_{p,r}|}{p^{dp^k}}.
\tag{23}
\]

The normalized family in (21) meets at least

\[
\boxed{
\left\lceil
\frac{(p^{H_{p,r}(k)}-1)^{\ell-1}}
{|C_{p,r}(k)|^\ell}
\right\rceil
}
\tag{24}
\]

classes under arbitrary compatible phase coordinates and cyclic re-pointing.

Indeed, a compatible bijection commuting with \(E_k\) has the unique form

\[
h(a+p^ku)=\phi(a)+p^kH_a(u),
\]

where \(\phi\in G_{p,k}\) and each \(H_a\in G_{p,d}\) fixes zero.  This proves
(23).  If a phasewise gauge takes one member of the normalized family to
another, then every marked return \(E_k\) is conjugated to itself; hence every
phase coordinate lies in this centralizer.  The unique rank-\(p^k\) edge is
\(E_k\), so a cyclic re-pointing must align that edge and is therefore unique.
An orbit meets the normalized family in at most \(|C_{p,r}(k)|^\ell\) points,
which proves (24).

The bound is nonvacuous and grows exponentially in \(\ell\) for every valid
\(p,r,k\).  Writing \(L=\log_p(p!)\),

\[
\log_p\frac{|K_{E_k}|}{|C_{p,r}(k)|}
=p^kN_d(p-L)-N_kL\ge1,
\]

because \(L\le p-1\), \(N_d\ge1\), and
\[
p^kN_d-(p-1)N_k\ge p^k-(p-1)N_k=1.
\]
Thus \(|K_{E_k}|\ge p|C_{p,r}(k)|\) and
\(|K_{E_k}|-1>|C_{p,r}(k)|\).  For fixed \(p,k,\ell\) and
\(r\to\infty\), the leading coefficient of the logarithm is positive whenever

\[
(\ell-1)p\log p>\ell\log(p!).
\]

Thus phase erasure survives full compatible gauge both phase-asymptotically
for every finite depth and depth-asymptotically in the stated regimes.

## 5. Persistence under full compatible coordinates

Let \(G_{p,r}\) be the group of compatible bijections of \(X_r\). A rooted-tree automorphism chooses a permutation of the \(p\) children at every internal vertex, so

\[
|G_{p,r}|=(p!)^{N_r},
\qquad
N_r=1+p+\cdots+p^{r-1}=\frac{p^r-1}{p-1}.
\]

For \(k=1\), write \(C_{p,r}=C_{p,r}(1)\).

**Theorem PEF-003 (full-gauge lower bound).** The family in PEF-002 represents at least

\[
\boxed{
\left\lceil
\frac{\left(p^{S_r-pr}-1\right)^{\ell-1}}
{|C_{p,r}|^\ell}
\right\rceil
}
\]

distinct classes under arbitrary compatible phase coordinates and cyclic re-pointing.

**Proof.** This is the \(k=1\) case of the multiscale full-gauge corollary.
\(\square\)

Its logarithm has leading term

\[
\frac{p^r}{p-1}
\left((\ell-1)p\log p-\ell\log(p!)\right)+O(r).
\]

Thus the number of full-gauge classes is exponential in \(p^r\) whenever

\[
(\ell-1)p\log p>\ell\log(p!).
\]

This occurs on actual compatible quotient cycles: take \(\ell=4\) over addition by one modulo \(4\) when \(p=2\), and take \(\ell=p\) over addition by one modulo \(p\) when \(p\ge3\).

## 6. Realization above a quotient cycle

**Proposition PEF-005.** Let \(q:X_n\to X_n\) be compatible and suppose it has an \(\ell\)-cycle \(x_0,\ldots,x_{\ell-1}\). Every compatible phase tuple on \(X_r\), including the families above, occurs as the depth-\(r\) section tuple of a compatible lift \(F:X_{n+r}\to X_{n+r}\).

**Proof.** For each residue \(a\in X_n\), choose a compatible section \(A_a:X_r\to X_r\), using the prescribed \(A_i\) on the cycle residues. Define

\[
F(a+p^nt)=q(a)+p^nA_a(t)\pmod {p^{n+r}}.
\]

Congruences of depth at most \(n\) are preserved by \(q\); deeper congruences lie within one residue ball and are preserved by \(A_a\). Thus \(F\) is compatible and has the required sections. A finite compatible map also extends to \(\mathbb Z_p\) by choosing all higher output digits to be zero. \(\square\)

An abstract cycle length should not be assumed realizable without such a quotient map; the explicit regimes in PEF-003 use actual adding-machine cycles.

## 7. Restricted-gauge reversible residual

Full gauge makes return holonomy complete for invertible portraits, but representative translations are much smaller. Let \(H_r\) be the compatible bijections of \(X_r\) fixing zero. Since the full tree automorphism group is transitive on the \(p^r\) leaves,

\[
|H_r|=\frac{|G_{p,r}|}{p^r}
=((p-1)!)^r(p!)^{N_r-r}.
\]

**Proposition PEF-004b.** Choose \(A_0,\ldots,A_{\ell-2}\in H_r\) freely and set

\[
A_{\ell-1}=(A_{\ell-2}\cdots A_0)^{-1}.
\]

Every marked return is the identity, yet the family meets at least

\[
\left\lceil\frac{|H_r|^{\ell-1}}{\ell p^r}\right\rceil
\]

representative-translation-and-rotation classes.

**Proof.** Identity of all cyclic returns follows from invertibility. If a translated target also fixes zero, then \(c_{i+1}=A_i(c_i)\), so \(c_0\) determines all translation parameters. There are at most \(p^r\) choices for each of \(\ell\) cyclic alignments. \(\square\)

This residual is coordinate-relative. PEF-003 is the statement showing that noninvertibility can preserve a large fiber even under full compatible gauge.

## 8. Known algebraic compression remedy

For context, let \(F\in\mathbb Z_p[X]\) have degree \(d\), and let \(x_i\) be a cycle modulo \(p^n\). With

\[
b_i=\frac{F(x_i)-x_{i+1}}{p^n},
\qquad
K=\min\left(d,\left\lceil\frac rn\right\rceil\right),
\]

the phase section modulo \(p^r\) is

\[
A_i(t)\equiv
b_i+\sum_{k=1}^{K}p^{n(k-1)}D^{(k)}F(x_i)t^k
\pmod {p^r},
\]

where \(D^{(k)}\) is the \(k\)-th Hasse derivative. It is determined by

\[
b_i\bmod p^r,
\qquad
D^{(k)}F(x_i)\bmod p^{r-n(k-1)}.
\]

Thus a sufficient phase record uses

\[
r+Kr-\frac{nK(K-1)}2
\]

base-\(p\) digits per phase. For fixed degree this is \(O(dr)\), versus \(\Theta(p^r)\) bits needed by the equal-return compatible family.

This section formula and same-degree closure are already present in rooted-tree polynomial literature. PEF-006 is included as a practical remedy and contrast, not as a novelty claim. It requires integral Hasse coefficients; it must not be extended uncritically to all integer-valued polynomials.
