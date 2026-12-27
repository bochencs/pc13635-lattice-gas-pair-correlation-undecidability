# Undecidability with pair decay

**Theorem.** For each fixed \(d\ge2\) there is a computable map taking a finite Wang tile set to rational \(\rho>0,\ g(r)\) on the full ball \(0<|r|\le R\) of an integer radius such that the following are equivalent.

1. The set tiles the plane.
2. The binary data are realizable by a stationary process on \(\mathbb Z^d\).
3. They are realizable by such a process with \(\mathbb E\eta_0\eta_r\to\rho^2\) as \(|r|\to\infty\).

Thus **both decision problems are undecidable** by Berger's domino theorem. This construction uses [ordinary.md](ordinary.md), Section 1 only. Use its duplicated tile and global bits. The proof does not require a priori information on any tiling frequencies.

## 1. A finite rational input

Use the cell moments in that section with \(K=1\). Give each bit, including each duplicate, two positions for its two possible values. Add three positions always occupied, indexed by \(0,1,2\). Write \(Z_i(n)\) for the resulting indicators at cell \(n\), with \(i=3,4,\ldots,N-1\) for the paired positions. Each cell uses exactly
\[
                       M=3+(N-3)/2
\]
occupied positions. All cell pair entries \(M_{ij}(k)\) for \(k=0,\pm e_1,\ldots,\pm e_d\) are known rational numbers by expanding complements. Formally \(\sum_{i,j}M_{ij}(k)=M^2\) and \(\sum_i M_{ii}(0)=M\), just by complementarity.

Let
\[
  a_i=20(4^i-1)e_1,\quad A=|a_{N-1}|,\quad
  P=1000dA,\quad R=5P/4,\qquad {\cal D}=\{a_j-a_i\}.
\]
These offsets have unique three-term sums up to permutation, by base four. Nonzero oriented differences have unique ordered representations. Distinct differences have distance at least 20.

Write \(w_m(s)\) for the probability of \(s\in\mathbb Z^d\) after \(m\) steps of a walk with independent coordinates, each step having probabilities \(1/4,1/2,1/4\) at \(-1,0,1\). In particular \(w_0\) is concentrated at zero. The input is
\[
 \rho=M/P^d,\qquad
 q(r)=\frac1{P^d}\sum_{k\in\{0,\pm e_1,\ldots,\pm e_d\}}\sum_{i,j}
           M_{ij}(k) w_{\|k\|_1}(r-Pk-a_j+a_i),\qquad
 g(r)=q(r)/\rho^2 .                                                  \tag{1}
\]
This specifies every entry, including all zeros. One can immediately detect a violation of any two-site probability bound and output a fixed impossible instance in that case. For example take \(\rho=1/2\) and all zero joint probabilities at distances up to 2. Three successive sites could then contain at most one particle. Such a fallback cannot occur on a tileable input by the forward proof below.

## 2. From a tiling to a decaying process

Take a stationary field of cells realizing the specified cell moments as in Section 1 of ordinary.md. Independently take \(d\) independent two-sided walks \(W_\ell\) in \(\mathbb Z^d\) with the step law just specified, stationary independent increments, and \(W_\ell(0)=0\). Place a cell at
\[
               C_n=Pn+\sum_{\ell=1}^d W_\ell(n_\ell),\qquad n\in\mathbb Z^d .
\]
Put the particles of this cell at \(C_n+a_i\) for its occupied roles. For every \(k\),
\[
 \|C_{n+k}-C_n-Pk\|_\infty\le\|k\|_1,\qquad
 |C_{n+k}-C_n|\ge (P-d)|k|.
\]
The second inequality uses Euclidean norm. Therefore sites do not collide. Within distance \(R\) only same-cell and nearest-cell pairs occur, since \(\sqrt2(P-d)-A>R\). Conversely every nearest-cell pair lies in the radius. Each relative center displacement has law \(Pk+w_{\|k\|_1}\), meaning the walk displacement translated by \(Pk\).

Average the resulting law over translations by all points of \([-B,B]^d\cap\mathbb Z^d\), and take any subsequential weak limit as \(B\to\infty\). The limit is stationary by the vanishing boundary fraction. Its density is \(\rho\) and, for every fixed \(r\ne0\), its pair probability is
\[
 \frac1{P^d}\sum_{k\in\mathbb Z^d}\sum_{i,j}
        \mathbb E[Z_i(0)Z_j(k)]w_{\|k\|_1}(r-Pk-a_j+a_i).                \tag{2}
\]
Indeed only finitely many \(k\) can contribute at each \(r\), by the preceding separation bound. In averaging over origins one can replace the condition \(C_n+a_i\in[-B,B]^d\) by \(Pn\in[-B,B]^d\). The strong law of large numbers gives \(\max_{|n|\le c B}|C_n-Pn|=o(B)\) almost surely for each fixed \(c\), and no larger indices are relevant for \(c\) sufficiently large by the deterministic separation bound. The change therefore concerns \(o(B^d)\) indices and the normalized error is bounded, so its expectation goes to zero. Now use cell stationarity and independence of the walks. This proves (2) and the corresponding single-site formula. In particular (2) gives (1) on the prescribed ball.

### 2.1 Decay for arbitrary long-range cell statistics

Let \(H=\|r\|_1/P\to\infty\). For a summand with nonzero walk probability, \(m=\|k\|_1\) satisfies
\[
                        |H-m|\le(dm+A)/P .
\]
Thus \(m\) is comparable to \(H\). For integer \(s\) the exact formula is
\[
 w_m(s)=\prod_{\ell=1}^d 4^{-m}\binom{2m}{m+s_\ell}.
\]
It follows that \(w_m(s)\le C_d m^{-d/2}\exp(-|s|^2/(2m))\) for \(m\ge1\). Indeed the ratio of a one-coordinate binomial to the central one is a product of \((m-j+1)/(m+j)\) for \(1\le j\le |s_\ell|\). Bound each factor by \(\exp(-(2j-1)/(2m))\) and use the central binomial bound.

For fixed \(L\), on \(|r-Pk|\le L\sqrt H\) we have \(m=H+O_L(\sqrt H)\). Stirling's formula gives, uniformly there and over all offsets,
\[
 w_m(r-Pk-a_j+a_i)
       =(\pi H)^{-d/2}\exp(-|r-Pk|^2/H)+o_L(H^{-d/2}).
\]
There are \(O_L(H^{d/2})\) such terms in \(k\). Outside this region the preceding Gaussian upper bound gives a total tending uniformly to zero as \(L\to\infty\) after \(H\to\infty\). For instance group by integer annuli in \(|r-Pk|/\sqrt H\) and sum a polynomial times a Gaussian. In the central region we may therefore use the same kernel for all roles. Since the occupied count is fixed,
\[
                         \sum_{i,j}\mathbb E[Z_i(0)Z_j(k)]=M^2
\]
for every \(k\), regardless of the long-distance cell law. Finally
\[
 \sum_{k\in\mathbb Z^d}(\pi H)^{-d/2}\exp(-|r-Pk|^2/H)\longrightarrow P^{-d}
\]
by Riemann sums of mesh \(P/\sqrt H\), uniformly in the translate. Thus (2) tends to \(M^2/P^{2d}=\rho^2\).

## 3. Every realization gives a tiling

Assume only stationarity and the entries (1), with no decay assumption. All assertions of impossibility for a pair of probability zero hold simultaneously at every location by countability.

### 3.1 Identifying the cells

Use the maximum norm for the geometric tests in this section. Two occupied sites are close if their distance is at most \(2A\). Their difference then belongs to \({\cal D}\) by (1), since \(2A\sqrt d<R\) and the other supports are far away. Thus they are at distance at most \(A\), so closeness is transitive. Each class is finite.

Each class of at least three sites is contained in a translate of \(\{a_i\}\) or its reflection. To verify this choose two sites and translate the first to zero. Their oriented difference is \(\delta=a_v-a_u\) with \(u\ne v\). Any other site \(s=a_i-a_j\) has \(s-\delta\in{\cal D}\). The three-term uniqueness forces \(j=u\) or \(i=v\), since \(a_i+a_u-a_j-a_v\) must reduce to a difference. Thus the other sites belong to \(\{a_i-a_u\}\) or \(\{a_v-a_j\}\). Except at \(0,\delta\) these alternatives are disjoint and cannot both occur in the same class. Indeed the difference \(a_i+a_j-a_u-a_v\) for \(i,j\notin\{u,v\}\) is excluded by three-term uniqueness. Any third site fixes the orientation, and then the chosen pair fixes the translate.

For each complementary pair of roles, the difference between their offsets has prescribed joint probability zero by (1) and uniqueness of nonzero differences. Thus every class has size at most \(M\). But conditional on occupation at zero, the expected number of sites in its class, including itself, equals
\[
 1+\frac1\rho \sum_{0<\|r\|_\infty\le2A} q(r)
 =1+\frac{M^2-M}{P^d\rho}=M .
\]
Consequently every class has exactly \(M\) sites almost surely. Its three distinguished positions and one position of each complementary pair are present. Its unique center \(c\) and sign \(\sigma\) are defined by the representation \(c+\sigma a_i\) of its members. In particular the center is occupied since \(a_0=0\).

### 3.2 Recognizing all nearest neighbors

For an axis step \(e=\pm e_\ell\) let
\[
                       B_e=Pe+[-3A,3A]^d .
\]
The whole box lies inside the prescribed radius. Suppose one ordered pair of occupied sites in two cells has displacement in \(B_e\). The center displacement is \(Pe+t\) with \(\|t\|_\infty\le5A\). All pairs between these two cells then have displacements within \(7A\) of \(Pe\), still inside the radius. The only possible support of (1) there is \(Pe+{\cal D}+[-1,1]^d\).

Let \(\sigma,\sigma'\) denote the two signs. For all three distinguished positions on each side, we have
\[
                  t+\sigma'a_j-\sigma a_i\in {\cal D}+[-1,1]^d .
\]
All offsets are divisible by 20, so the small error in \([-1,1]^d\cap\mathbb Z^d\) is the same vector \(u\) for all pairs. Write \(s=t-u\). We use the elementary fact
\[
      x,\ x+\delta,\ x-\delta\in{\cal D},\quad
      \delta=a_v-a_u\ne0\quad\Longrightarrow\quad x=0.                 \tag{3}
\]
Indeed for \(x=a_i-a_j\ne0\), the condition with plus sign forces \(i=u\) or \(j=v\), and the one with minus sign forces \(i=v\) or \(j=u\). No combination is possible since \(i\ne j,\ u\ne v\).

If \(\sigma=\sigma'\), take positions 0 and 1 and apply (3) to get \(s=0\). Otherwise \(s,s-\sigma a_i,s-2\sigma a_i\in{\cal D}\) for \(i=1,2\). Applying (3) to the middle element would force both \(s=\sigma a_1\) and \(s=\sigma a_2\), impossible. Therefore the signs agree and the centers differ by \(Pe+u\), with \(\|u\|_\infty\le1\). In particular every pair of sites across the two cells has displacement in \(B_e\).

There is at most one such neighboring cell per direction, since two candidate centers would be within distance 2 of each other and hence in the same cell. Conditional on occupation at zero, the expected count of occupied sites in \(B_e\) equals
\[
                      \rho^{-1}\sum_{r\in B_e}q(r)
                           =\frac{M^2}{\rho P^d}=M .
\]
Thus each cell has a neighbor in every direction, almost surely. The maps to opposite neighbors are inverses. The maps commute, since taking two steps in the two different orders gives centers differing by at most 4, necessarily in the same class. These are pointwise conclusions about the configuration.

### 3.3 Reading the constraints

The center process is stationary and has intensity \(\rho/M=P^{-d}\). This follows by summing over the possible roles of the occupied origin and translating the corresponding center to zero. Condition on a center at zero and read the bits by its orientation. For distinct roles \(i,j\), the probability that both are present in this cell equals
\[
                         P^d q(a_j-a_i)=M_{ij}(0).
\]
Indeed a pair with that nonzero difference has exactly these roles in the positive orientation, or their reversal in the negative orientation. Translating the associated center to zero as before counts each such cell once. A distinguished position gives each single probability as well. Thus all within-cell squared constraints and exclusions of Section 1 of ordinary.md hold, and \(X\ne Y\) at the selected center with probability \(p>0\). Almost surely the within-cell constraints hold at all centers by stationarity and countability.

Orient each connected component of cells by its common sign, so that a positive logical step \(e_\ell\) is taken using the physical neighbor in direction \(\sigma e_\ell\). If the distinct roles \(i,j\) have \(M_{ij}(e_\ell)=0\), then every displacement
\[
                     Pe_\ell+a_j-a_i+u,\qquad\|u\|_\infty\le1
\]
has zero pair entry. This follows by separation of the distinct differences, including separation from zero. In a negatively oriented component reverse the ordered physical pair to apply this same exclusion. Thus the corresponding logical pair is impossible. This enforces the forbidden Wang matches using the duplicated roles. It also propagates each global bit by forbidding the two discordant pairs between its first position in one cell and its duplicate in the next. Complement positions are available for both values.

Choose a realization with \(X\ne Y\) at the selected center. In its component the two global bits remain different. Equation (1) of ordinary.md now forces a tile at every cell of that component. Starting at this center and following the commuting invertible neighbor maps along the first two axes gives a Wang tiling of \(\mathbb Z^2\). Even a periodic return would cause no difficulty for this pullback. This completes the reverse implication and the theorem.
