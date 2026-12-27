# Binary pair data on the square lattice are undecidable

**Theorem.** Fix any \(d\ge2\). Given an integer radius \(R\) and rational numbers \(\rho>0,\ g(r)\) for every \(0<|r|\le R\), no algorithm decides whether a stationary binary process on \(\mathbb Z^d\) has these data.

We use only the classical undecidability of the Wang domino problem (Berger). The reduction specifies every short pair probability. The frequencies in an unknown tiling will cancel exactly. This proof concerns ordinary realizability. The examples in the reduction have a periodic set of distinguished positions, so the proof by itself does not give undecidability under a decay condition.

## 1. A finite list of bits at each site

Fix a nonempty finite set of Wang tiles, with specified horizontal and vertical allowed ordered pairs. Use these rules on axes 1 and 2. A tiling of the plane extends to the whole lattice by copying it on the other axes. Conversely, restrict to a plane. If a tiling exists, there is an invariant probability on tilings by taking a subsequential limit of box averages of its shifts. All cylinder constraints are closed.

We first give the cell construction for any fixed integer \(K\ge1\). We will prescribe all first and second moments of finitely many bits per cell for cell differences in \([-K,K]^d\). At cell \(n\) use a bit \(U_i\) and its duplicate \(U_i'\) for each tile type \(i\), and six further bits \(X,X',Y,Y',S_0,S_1\). Write \(T=\sum_i U_i\). Our target moments enforce the following conditions.

* At most one tile occupies a cell. Each duplicate agrees with its original in that cell. Neighboring occupied cells respect the Wang rules. Test each forbidden ordered pair using \(U_i(n)U'_j(n+k)=0\), including when \(i=j\).
* \(X=X'\) and \(Y=Y'\) at each cell. On each nearest-neighbor step the first copy agrees with the second copy at the next site. Thus \(X,Y\) are global bits.
* At each cell \(S_0,S_1\le T\), and
\[
                   X-Y+T=S_0+S_1.                                 \tag{1}
\]
* With prescribed probability \(p>0\), \(X\ne Y\).

All these conditions use moments of order at most two. Use zero products for exclusions, expected squared differences for equalities and \(\mathbb E[S_j(1-T)]=0\) after \(T\) is known to be binary. The expectations on shifts imply simultaneous almost sure constraints by countability. The event \(X\ne Y\) then forces \(T=1\) everywhere by (1), so any realization supplies a tiling. We next give the entire rational table and prove that every tileable instance realizes it.

### 1.1 Target moments for the tile bits

Choose \(D\) containing one representative per pair \(\{k,-k\}\) of nonzero displacements in \([-K,K]^d\), taking all positive unit steps. Write \(m=|D|,\ L=2K+1,\ V=L^d\). For \(k\in D\), the ordered types \(i,j\) are called allowed unless a Wang rule at \(k\) forbids them. On the discrete torus of side \(L\) form the finite list of patterns

1. the empty torus,
2. one tile of type \(i\) at zero for every \(i\),
3. a tile of type \(i\) at zero and one of type \(j\) at \(k\), for every allowed \((i,j,k)\).

Repeat a pattern periodically and take a uniform translate. All resulting fields obey the exclusions. Distinct short differences remain distinct modulo \(L\). In particular a doubleton contributes \(1/V\) to its own oriented pair entry and zero to every other entry indexed by \(D\). Its first moments count each of its two tiles with weight \(1/V\).

Let \(w\) be the reciprocal of the number of listed patterns. Define the target tile moments by the equal-weight mixture of those fields. Use \(t=\mathbb ET\), and write \(t_k=\mathbb E[T(0)T(k)]\), so \(t_0=t\). Fix
\[
                       p=\frac{w}{2(1+mV)}.                       \tag{2}
\]

### 1.2 Hiding the unknown tiling frequencies

Assume there exists an invariant law of full tilings. Denote its single and pair probabilities by \(\alpha_i,\alpha_{ijk}\), with \(k\in D\). Give this law weight \(p\) and change the torus pattern weights to
\[
 \begin{array}{ll}
  w-pV\alpha_{ijk} &\text{for a doubleton }(i,j,k),\\
  w+pV(2m-1)\alpha_i &\text{for a singleton }i,\\
  w-p[1+(m-1)V] &\text{for the empty pattern}.
 \end{array}                                                       \tag{3}
\]
These numbers are nonnegative by (2). They sum to \(1-p\), since the doubleton probabilities sum to \(m\). The changed mixture including the full tilings has the original target tile moments exactly. Each lost pair entry cancels its full-tiling contribution. For the single entries, at any fixed \(k\) each of the two marginals of \(\alpha_{ijk}\) equals \(\alpha_i\) in its matching index. Thus removing doubleton weights loses \(2mp\alpha_i\) and adding the two other contributions restores it.

### 1.3 All further moments

Independently take a fair global \(X\). On the full-tiling part set \(Y=1-X,\ S_0=S_1=X\). On the remaining part set \(Y=X\). There put both \(S\)'s zero on empty cells and choose \((1,0),(0,1)\) with equal probability independently on occupied cells. Repeat \(X,Y\) and all \(U_i\)'s in the primed positions. Every moment involving a duplicate is prescribed by replacing it with the original. Equation (1) holds in both parts.

The following formulas prescribe the table without using any unknown tiling statistics. Global copies have mean \(1/2\), common-copy products \(1/2\) and \(XY\) products \((1-p)/2\). Products of either global bit with a tile bit have expectation half its mean. Each \(S_a\) has mean \(t/2\). For any admissible cell difference \(k\), including zero,
\[
 \begin{aligned}
 \mathbb E[S_a(0)U_i(k)] &=\tfrac12\mathbb E[T(0)U_i(k)],\\
 \mathbb E[X S_a(k)] &=(t+p)/4,\qquad
 \mathbb E[Y S_a(k)] =(t-p)/4.
 \end{aligned}
\]
At one cell the mixed \(S_0S_1\) moment is \(p/2\). At distinct cells, \(\mathbb E[S_a(0)S_b(k)]=(t_k+p)/4\). All formulas follow by conditioning on the two parts. Diagonal squares equal first moments. This finishes the computable table.

For clarity, even on a nontileable instance the formal table enforces the listed constraints. The \(U\) exclusions follow from the torus mixture. The duplicate equalities and \(\mathbb E(X-Y)^2=p\) follow directly. Also \(\mathbb E S_aT=t/2\), \(\mathbb E(X-Y)T=0\),
\(\mathbb E(S_0+S_1)^2=t+p\), and
\(\mathbb E[(X-Y+T)(S_0+S_1)]=t+p\).
They give expected squared discrepancy zero in (1). None of these tests needs a product of two copies of the same role at distinct sites.

## 2. One binary variable per lattice site

Set \(K=4d+1\) in Section 1. Add three roles, numbered \(0,1,2\), whose bits are always one. Index all the remaining roles consecutively from 3. Write \(Z_i(n)\) for the resulting bits, and let \(m_i, M_{ij}(k)\) denote the formal single and pair entries. Set
\[
 a_i=4^i e_1,\qquad P>10\max_i |a_i|,\qquad R=4dP,
\]
where \(P\) is an integer. Let \(A=\{a_i\}\). All congruences below are modulo \(P\) in every coordinate. Sums of three elements of \(A\), allowing repetitions, are distinct unless the multisets agree. This follows by base four, and the inequality on \(P\) prevents wraparound. In particular each nonzero oriented difference of offsets has a unique ordered representation.

Prescribe the physical density and pair entries by
\[
 \rho=P^{-d}\sum_i m_i,\qquad
 q(r)=P^{-d}\sum_{\substack{i,j,k\\r=Pk+a_j-a_i}}M_{ij}(k),
 \qquad g(r)=q(r)/\rho^2\quad(0<|r|\le R).                     \tag{4}
\]
The radius ensures \(\|k\|_\infty\le K\) for every summand. The prescription is finite and rational. If the Section 1 table is realizable, put \(Z_i(n)\) at \(Pn+a_i\), put zeros elsewhere, and randomize the origin uniformly modulo \(P\). Stationarity of the cell field gives stationarity under all shifts, and counting origin positions gives exactly (4).

We now prove the converse.

### 2.1 Recovering the three fixed positions

In any stationary realization all occupied sites at distance \(\le R\) have a difference congruent to an element of \(A-A\), by the zero entries of (4). This holds simultaneously everywhere almost surely. Write \(D_A=A-A\) modulo \(P\).

Fix a nonzero difference \(\delta=a_j-a_i\) with \(i,j\in\{0,1,2\}\). Call a site a start if it and its translate by \(\delta\) are occupied. Within any lattice cube of side \(P\) (that is, \(P\) integer points per side), there is at most one start. Indeed for starts separated by \(s\), all four sites have pair distances below \(R\), so \(s,s+\delta,s-\delta\in D_A\). If \(s=a_r-a_t\) modulo \(P\) is nonzero then \(r\ne t\). Since \(s+\delta\) is a difference, uniqueness of three-term sums forces \(r=i\) or \(t=j\). Otherwise neither positive offset in \(a_r+a_j-a_t-a_i\) could cancel a negative one. Similarly \(s-\delta\in D_A\) forces \(r=j\) or \(t=i\). Together these alternatives are impossible. Thus \(s=0\) modulo \(P\). Distinct sites in the cube cannot have this separation.

Each start has probability \(P^{-d}\) by (4). Every side-\(P\) cube therefore has exactly one start almost surely, simultaneously over all cubes. The starts form a single coset of \(P\mathbb Z^d\). To see this directly, take a start \(x\), regard it as the lowest corner of a cube and shift the cube by one step along any positive axis. The new start lies on the opposite face. The preceding congruence proof still applies to the old and new starts since their distance is at most \(P\sqrt d\). Hence the new start is \(x+P e_\ell\) for that axis. Reflect the cube for the negative step, then iterate. These lattice translates already exhaust the allowed number of starts.

Take \(\delta=a_1-a_0\) and write one start as the temporary origin. Each occupied residue \(s\) must satisfy \(s,s-\delta\in D_A\), because there is a translated copy of the distinguished pair within distance \(P\sqrt d+|\delta|<R\). The same cancellation argument shows
\[
                    s\in A-a_0\quad\text{or}\quad s\in a_1-A.        \tag{5}
\]
The intersection consists of \(0,\delta\). Moreover a residue \(a_i-a_0\) with \(i\ge2\) cannot coexist at distance \(\le R\) with \(a_1-a_j\) for \(j\ge2\). Their difference \(a_i+a_j-a_0-a_1\) is excluded by the three-term property.

Now use the starts for \(a_2-a_0\). They and their ends recur with period \(P\) on every axis. At least one of these two residues is outside \(\{0,\delta\}\), since their nonzero difference is distinct from \(\pm\delta\). Its copies are within \(P\sqrt d\) of every site. They select one alternative in (5) globally. In the first alternative, uniqueness of the oriented representation of \(a_2-a_0\) forces its two endpoints to be \(0,a_2-a_0\) modulo \(P\). In the second they are \(a_1-a_2,\delta\). Thus there is a sign \(\sigma=\pm1\) and a phase \(c\) modulo \(P\) such that

* all occupations lie at \(c+\sigma(Pn+a_i)\),
* all sites for roles \(i=0,1,2\) are occupied.

The sign and phase are determined by the two distinguished starts. They are unchanged by shifts through multiples of \(P\).

### 2.2 Reading the other moments

Condition on the sign and phase, choose a representative of \(c\), and read off the field \(Z_i(n)\) at \(c+\sigma(Pn+a_i)\). Its conditional law is stationary under cell shifts. Mix these conditional laws with their original probabilities, using the indicated orientation in each case. Write \(\mathbb E_*\) for the resulting cell expectation.

For any \(i\ne j\) and \(r=Pk+a_j-a_i\) in the prescribed radius,
\[
                         P^d q(r)=\mathbb E_* Z_i(0)Z_j(k).           \tag{6}
\]
Indeed sum pair counts of displacement \(r\) over origins in one side-\(P\) cube. Its unconditional expectation is \(P^d q(r)\). With positive sign exactly one origin can contribute, at role \(i\), by the unique oriented difference. With negative sign the only possible origin is at role \(j\), and its other endpoint has role \(i\) at cell displacement \(-k\). Conditional stationarity gives the same oriented moment in both cases. This proves (6).

Using a fixed occupied role at one endpoint recovers each first moment. For distinct roles all within-cell and nearest-cell entries are recovered, since these displacements have length less than \(R\). These are precisely the data used in the exclusions and squared constraints of Section 1.3. In particular the duplicates for the global and tile bits avoid any need to distinguish the individual terms at residue zero. We obtain a tiling on the event \(X\ne Y\), of probability \(p>0\).

We have reduced the Wang domino problem to the ordinary binary pair decision problem. The input radius varies, while \(d\) is fixed and the entire ball of pair entries is prescribed. This proves the theorem.

## 3. Scope

The reduction precludes a uniform effective finite decision rule for rational data. It does not assert undecidability at a single fixed radius. Nor does it exclude the converging finite-volume approximations mentioned in the question. In comparison with the forbidden-pair interior and nearest-neighbor results in community solution 7530, the reduction uses general distances and requires exact equalities on the boundary.

The distinguished positions also show that these specific tables have no realization with pair decay. Every displacement in \(P\mathbb Z^d\) has pair probability at least \(3/P^d\) from the three occupied roles. This exceeds \(\rho^2\) since \(P^d\) is larger than the square of the number of roles. A separate argument is needed for a decision problem restricted to decaying realizations.
