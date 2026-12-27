# Undecidability of pair decay even with realizability guaranteed

**Theorem.** Fix \(d\ge2\). Even if the complete rational pair data on the input ball are promised to be realizable by a stationary binary process, there is no algorithm deciding whether they admit a stationary realization with pair probabilities converging to \(\rho^2\).

We give a separate reduction. The reduction can even supply an explicit finite rational mixture of periodic configurations as an ordinary witness for every tile set. On the same data a decaying realization exists exactly when the Wang tile set tiles the plane.

## 1. Two cell laws with identical short moments

Use the tile variables, their duplicates, the sparse torus mixture and the number \(p\) of [ordinary.md, Section 1](ordinary.md) with \(K=1\). We now need moments only at zero and the positive and negative unit steps. In particular no diagonal neighbor moments will be observed.

Add a fair global bit \(G\) and its duplicate. Include two more bits \(H,J\) per cell with
\[
       T=\sum_i U_i\le 1-G,\qquad H\le G,\qquad J\le 1-G,\qquad
       V=T+H,\qquad E=H+J.
\]
Thus \(V,E\) are binary. The bit \(E\) will determine whether the cell contains one extra particle. Replace the constraints on the bits \(S_0,S_1\) by
\[
               S_a\le V,\qquad X-Y+V=S_0+S_1.                       \tag{1}
\]
As before \(X,Y\) and their duplicates are global bits. They force \(V=1\) throughout a component on which \(X\ne Y\).

In both laws below first choose \(G\), the fields \(U,H,J\) and an event \(D\), constant across the whole lattice. Then choose an independent fair global \(X\). On \(D\), put \(Y=1-X\), \(S_0=S_1=X\). In every such case \(V=1\) throughout the lattice. Off \(D\), set \(Y=X\) and put both \(S\)'s zero when \(V=0\). At sites with \(V=1\) off \(D\), choose \((S_0,S_1)=(1,0)\) or \((0,1)\) independently with equal probabilities. Duplicate the indicated bits exactly. Both laws obey (1).

### Ordinary law for every input

* For \(G=0\), take the original equal-weight sparse torus mixture from ordinary.md, without the full tilings. Set \(H=0\) and take \(J\) to be an independent iid fair field. The event \(D\) is false.
* For \(G=1\), take \(T=J=0\). Choose the whole field \(H\) by the following mixture.

| Weight conditional on \(G=1\) | Field \(H\) | Event \(D\) |
|---|---|---|
| \(p\) | all ones | true |
| \(p\) | all zeros | false |
| \(2p\) | alternating by parity of the sum of coordinates, with fair phase | false |
| \(1-4p\) | iid fair | false |

These weights are nonnegative by the choice of \(p\). Conditional on \(G=1\), each \(H\) has mean \(1/2\) and its joint probability of two ones on each unit edge is \(p+(1-4p)/4=1/4\).

### Second law when the plane can be tiled

* For \(G=0\), use the full tiling with conditional weight \(p\) and the adjusted sparse torus law (3) of ordinary.md with the remaining weight. Take \(D\) to be the full tiling part. Use \(H=0\) and independent iid fair \(J\).
* For \(G=1\), take \(T=J=0\), use iid fair \(H\), and let \(D\) be false.

In the second law \(E\) is an iid fair field, even after averaging over \(G\). In both laws \(\Pr(D)=p/2\). The conditional first and nearest-neighbor second moments of \(G,U_i,H,J,E,V\) agree for each value of \(G\). For \(G=0\) this follows from the frequency cancellation of ordinary.md and independence of \(J\). For \(G=1\) it follows from the preceding unit-edge computation.

To see equality of all other moments, write \(v=\mathbb EV\) and \(a=\Pr(D)=p/2\). Products of \(X\) or \(Y\) with any of \(G,U_i,H,J,E,V\) have expectation half the other mean, since even conditional on those fields and on \(D\), each global bit is fair. Also \(\mathbb E XY=(1-a)/2\). The conditional mean of each \(S_b\) given those fields and \(D\) is \(V/2\). Finally
\[
 \begin{aligned}
  \mathbb E X S_b&=(v+a)/4,\qquad
  \mathbb E Y S_b=(v-a)/4,\qquad
  \mathbb E S_0 S_1=a/2,\\
  \mathbb E S_b(0) S_c(k)&=(\mathbb E V(0)V(k)+a)/4
                  \qquad (|k|=1).
 \end{aligned}
\]
These identities include all remaining mixed products. Thus both laws have identical short moments. The first law computes them using finite rational arithmetic.

## 2. Physical lattice data and the positive direction

Use the geometric construction and walks in [decay.md](decay.md). Assign complementary positions to each actual bit \(G,U_i,H,J,X,Y,S_0,S_1\) and to all duplicates. The sums \(T,V\) need no positions. Include the three always occupied positions. Call these the base roles. There are exactly \(M\) occupied base roles per cell. Give \(E\) just **one** further role, occupied when \(E=1\). Include its offset when defining \(A\). Increase the scale to \(P=1000d^2A\), with \(R=5P/4\). Retain the pair formula (1) of decay.md for all roles but take
\[
                              \rho=(M+1/2)/P^d .
\]

The ordinary law combined with the independent walks gives a stationary realization by the translation averaging of decay.md, Section 2. The bounded variable count changes only the density formula. In the second law the total occupied count is \(M+E\), with \(E\) iid fair. For every nonzero cell separation the expected product of the two counts is therefore \((M+1/2)^2\). This is precisely the factor needed in Section 2.1 there, since for physical distance tending to infinity the contributing cell differences are eventually nonzero. Thus a tiling gives a decaying realization.

### A finite ordinary witness

For the first law take all independent site marks on the index torus of side 6 and repeat them. The sparse torus of side 3 and the alternating field of period 2 both fit this period. The required one-site and unit-edge moments remain unchanged, since adjacent sites have distinct residues. Independently draw \(d\) vectors \(D_\ell\) with law \(w_1\), and use centers
\[
                       C_n=Pn+\sum_{\ell=1}^d D_\ell (n_\ell\bmod 2).
\]
Each unit-edge displacement has the same deviation law \(w_1\) as before by symmetry. Every other difference satisfies the same deterministic separation bounds. Thus counting the \(6^d\) cells in a physical period and taking a uniform translate modulo \(6P\) gives exactly the prescribed data. All choices have finite rational distributions computable without any tiling. The witness can be furnished as part of the input. The second law used for decay still uses the walks of unbounded duration.

## 3. Recovering variable-size cells

Suppose the data have any stationary realization. The close-site classes and their representations by oriented subsets of offsets are obtained exactly as in decay.md, Section 3.1. The proof that there are no two occupied roles of a complementary pair is unchanged. A class has some number \(B\le M\) of occupied base roles and an extra indicator \(e\in\{0,1\}\). For classes with two sites the unordered roles are determined by their difference. For a singleton provisionally use \(B=1,\ e=0\).

Let \([f]\) denote expected sum of \(f(B,e)\) per unit volume over classes. More explicitly use the lexicographically first site of each class as representative and take the expectation of the sum for representatives at zero. Any translation-equivariant counting of members or of ordered within-class pairs gives the same intensity if counted at the first endpoint instead of the representative. This follows by summing the finitely many possible displacements and translating each term. Hence (1) of decay.md and the unique nonzero oriented differences give
\[
 \begin{aligned}
 [B+e]&=(M+1/2)/P^d,\\
 [B(B-1)]&=M(M-1)/P^d,\\
 [Be]&=M/(2P^d).
 \end{aligned}                                                       \tag{2}
\]
The second line sums all nonzero differences between distinct base roles. The third counts differences from a base role to the extra role. In a reflected cell the extra role is the first endpoint for such a difference, again counting each mixed pair once.

For every class,
\[
                 \frac{B(B-1)}{M-1}+\frac{Be}{M}\le B+e .
\]
Equality requires \(B=M\), since the class is nonempty. Equation (2) gives equality in expectation. Thus almost surely every class has all \(M\) base occupations, including the three distinguished positions. The geometric center and orientation are now well defined, and the center intensity is \(P^{-d}\) by (2).

The three distinguished positions still imply orientation agreement and unique adjacent centers with displacements \(Pk+u,\ \|u\|_\infty\le1\), whenever a pair falls in the corresponding neighbor box of decay.md. To prove existence for each signed step \(k\), sum the prescribed entries at
\[
             Pk+a_1-a_0+u,\qquad \|u\|_\infty\le1 .
\]
Their sum is \(P^{-d}\) by (1) of decay.md. Each ordered edge from a center to its physical \(k\)-neighbor contributes exactly one such pair, using the reversed roles in negative orientation. There are no other contributions by separation and uniqueness of the nonzero difference. Since at most one such neighbor can occur per center, every center has one. The commuting and inverse-step arguments of decay.md apply unchanged.

Within a cell the distinct-role moments conditional on a center at zero follow exactly as in Section 3.3 of decay.md, including the extra role using a distinguished role to recover its mean. This enforces \(E=H+J\) by the expected squared difference, all exclusions, and (1). For example the upper bounds on \(T,H,J\) use zero pair probabilities with the appropriate value position of \(G\), along with the within-cell tile exclusions. The duplicate positions enforce propagation of \(G,X,Y\) and all Wang rules via the neighbor exclusions. In particular the probability of a center at zero with \(X\ne Y\) is \(a/P^d>0\).

## 4. The density obstruction

Within the connected component of such a center we have \(V=1\). If \(G=0\), every cell contains a tile and we obtain a Wang tiling as before. If no tiling exists, necessarily \(G=1\) throughout this component. Thus \(H=1,\ J=0,\ E=1\) there. We show that this positive-probability event contradicts pair decay.

Starting at this center at zero, follow the commuting physical neighbor maps indexed by \(n\in\mathbb Z^d\), and denote the resulting centers by \(c_n\). Each step has error at most one in maximum norm from its nominal step. Hence
\[
           \|c_{n+k}-c_n-Pk\|_\infty\le \|k\|_1.
\]
In particular all \(c_n\) are distinct since \(P>d\). For \(\|n\|_\infty\le b\) their entire cells lie in the centered cube of radius \((P+d)b+A\). On the specified event the empirical densities in these cubes have lower limit at least
\[
                  \frac{M+1}{(P+d)^d}>\frac{M+1/2}{P^d}=\rho.         \tag{3}
\]
For the strict inequality, \((1+d/P)^d\le e^{d^2/P}\le1+2d^2/P\), and \(P=1000d^2 A\) with \(A>M+1\).

In every stationary realization with pair decay, the empirical density of growing cubes converges in mean square to \(\rho\). Indeed the variance is the average of the covariances of all ordered pairs in the cube. Bounded differences contribute a vanishing fraction, and the remaining covariances are uniformly small as the difference cutoff increases. This excludes (3) on any event of positive probability. Therefore decay implies tileability, completing the reduction under the promised ordinary realizability.
