# PC-13635. Every sufficiently large fixed radius

**Theorem.** Fix \(d\ge2\). There are an integer \(R_*\) and an open interval \(I\subset(0,1)\) such that for **each fixed** \(R\ge R_*\) and **each fixed rational** \(\rho\in I\) all the following decisions on rational pair tables of radius \(R\) are undecidable.

1. Is there a stationary binary realization?
2. Is there one with pair decay?
3. Given also a finite rational mixture of periodic configurations realizing the input, is there a realization with pair decay?

The first two problems remain undecidable on the same rational polynomial curve of degree at most two. The third has such a curve of its own, with the ordinary witness using a fixed common period. In each case the parameter runs over \(x=1/n\) for all sufficiently large integers \(n\). Each curve and period may depend on \(d,R,\rho\). The reflected interval \(1-I\) works as well, by exchanging particles and holes.

**Corollary.** For every sufficiently small fixed positive rational density, all three conclusions hold at every sufficiently large fixed radius, where the threshold may depend on the density. The same is true for densities sufficiently close to one.

The proof extends [UNDECIDABLE](../PC13635_review/UNDECIDABLE.md) to longer cell separations. Simply projecting a large table to a smaller one would not give a decision reduction. We give an explicit computable extension of the tables without using the unknown tiling frequencies.

## 1. Parameters fixed before the input

Use the single fixed finite tile system and nonrecursive enumerable set \(B\subset\{6,7,\ldots\}\) of UNDECIDABLE §1. Include the equality rule on axes beyond the first two among the forbidden-pair tests, excluding unequal tiles there. Keep exactly the roles of its §4 in both constructions. In particular \(G,H,J,H_C\) and the four labels \(C\) are available, and the only unpaired extra role is \(E=H+J\). Write \(M\) for the number of occupied base roles. It is independent of the radius and the parameter. Use the offsets and spacing \(A,P=1000d^2 A\) of [promise](promise.md), and put
\[
 R_*=5P/4,\quad I=\left(\frac M{P^d},\frac{M+1/2}{P^d}\right),
 \qquad c=P^d\rho-M .
\]
Here \(0<c<1/2\), and \(c=1/2\) also works. To verify the corollary one can take any integer \(P\ge1000d^2A\) divisible by four and use \(R_*=5P/4\). The intervals for successive choices \(P,P+4\) overlap. Indeed
\[
 M(1+4/P)^d\le M e^{4d/P}\le M+8Md/P < M+1/2
\]
since \(A>M+1\). Their lower endpoints tend to zero and all geometric bounds improve as \(P\) increases.

Use independent Bernoulli variables of mean \(c\) for the extra count in the pair-decaying constructions.

Fix \(R\ge R_*\), set
\[
 K=\left\lceil (R+A)/(P-d)\right\rceil,\qquad L=2K+1,\qquad N_L=L^d
\]
and use all cell differences in \([-K,K]^d\). The separation bound in [decay](decay.md) §2 implies that no other difference contributes. The cell indicators and the table formula (1) there are unchanged, except that the sum over \(k\) includes this whole cube and the density is \((M+c)/P^d\). The entries on the ball of radius \(R_*\) still use only zero and signed unit differences. Therefore all reverse arguments use that smaller ball.

Use the sparse torus mixture of [ordinary](ordinary.md) §1 at this \(K\), and replace \(p\) in its (2) by the smaller of that value and \(c^{N_L}\). Formula (3) there remains a nonnegative cancellation of the full tiling frequencies at every indicated difference. No role, alphabet or spacing depends on \(K\).

## 2. Label probabilities throughout the larger window

Take \(n\ge\max(6,L)\), \(x=1/n\). On the uniformly shifted periodic grid with marks \(n\mathbb Z\), the horizontal markers seen at positions \(0,k\) coincide if \(k_1=0\). They then give the same Bernoulli bit of mean \(x\). If \(0<|k_1|\le K\), their joint law assigns \(x,x,1-2x,0\) respectively to \(10,01,00,11\). Apply the same rule independently to the vertical markers with \(k_2\). This includes displacements along the extra axes, where both coordinates coincide. Thus the visible label pair probabilities \(\gamma^k_{CF}\) are polynomials of degree at most two in \(x\).

An auxiliary periodic field has exactly these visible tables. Independently for the columns and the rows, with probability \(Lx\) choose one marked residue uniformly modulo \(L\), and otherwise mark none. Repeat these residues and copy the field on every further axis. Each residue is marked with probability \(x\). Distinct residues cannot both be marked, and all nonzero differences of size at most \(K\) give distinct residues.

Use the split bits \(S_{C,a}\) of UNDECIDABLE §2. Its formulas (3) and (4) hold for every nonzero difference in this window. Indeed off the active event the fair choices are independent at distinct cells, and on it they use a common fair \(X\). The same-site equations do not change. Full tilings enter the unconditioned old moments only through the cancellation above. The additional moments involving the active event require only \(\gamma_C,\gamma_{CF}^k\). Thus every entry remains a rational polynomial of degree at most two.

## 3. Ordinary and decaying realizability

Set \(G=H=H_C=0\) identically and use independent iid Bernoulli \(J\) of mean \(c\), independent of the other variables. Here \(V_C=T_C\) in the notation of UNDECIDABLE, and the active event \(D=\{X\ne Y\}\) has probability \(p\). Use the formulas of its §3 with the preceding larger window. If \(n\notin B\) the required full tiling exists, and the second moment construction works. The iid extra count yields pair decay by [promise](promise.md) §2 with mean \(c\).

Conversely use the recovery of promise §3. Its three identities (2) change only in the first and third lines, with \(M+1/2\) replaced by \(M+c\), and \(M/2\) by \(Mc\). This follows by summing the complementary-role moments and using \(\mathbb E E=c\). The saturation inequality gives equality as before. The three distinguished sites recover all signed neighboring centers. The zero same-cell means force \(G=H=0\). The logical cell law conditional on a center at zero and on \(D\) is stationary by the bounded-displacement argument of [FIXED](../PC13635_review/FIXED.md) §2. It gives the prescribed label singles in a full tiling by UNDECIDABLE (2). Thus \(n\notin B\). If the input format insists on valid two-site probabilities, discard the finitely many initial violations as in UNDECIDABLE §3.

## 4. An ordinary witness on every input

Now take a fair global \(G\) and use the two parts below. Keep the propagation, splitting and exclusion constraints of UNDECIDABLE §4.

* When \(G=0\), take the original unadjusted sparse tile law, put \(H=0\), take independent iid Bernoulli \(J\) of mean \(c\), and keep \(D\) false.
* When \(G=1\), put \(T=J=0\). Choose \(H\) as independent Bernoulli variables of mean \(c\) on the torus of side \(L\), repeated periodically. Declare \(D\) true only when this torus is all ones, then with independent probability \(p/c^{N_L}\). Split \(H\) by the independent auxiliary labels of §2.

This law is available on every input and \(\Pr(D)=p/2\). In the second law, available when \(n\notin B\), move the active part to \(G=0\). There use the adjusted sparse law and full tiling, with \(D\) true precisely on that tiling part. For \(G=1\), take \(H\) iid of mean \(c\) on the full lattice, split by independent auxiliary labels, and keep \(D\) false. All choices of \(J\) are unchanged.

On each nonzero difference in the window the first law's torus \(H\) has independent entries. Thus all old moments, including the split \(H_C\) moments, agree with the second law. The labels conditional on \(D\) agree at all prescribed differences by §2. The fair global bit and the \(S\) formulas therefore give the same complete tables. The second law has iid extra counts and gives pair decay. Conversely, in any pair-decaying realization the density obstruction of promise §4 excludes \(D\cap\{G=1\}\) in the center-conditioned law, since
\[
                  (M+1)/(P+d)^d > (M+1/2)/P^d\ge\rho .
\]
The remaining full tiling has the required label law, so \(n\notin B\).

To give a periodic ordinary witness, repeat all independent site choices of the first law modulo \(L\). Every prescribed nonzero difference still sees distinct residues. For each walk separately take \(L\) independent step vectors of the original law, follow them by their negatives in the **same order**, then repeat the entire list. Every block of at most \(L\) consecutive increments consists of independent vectors of the original law. Indeed their indices are distinct modulo \(L\), and each vector has a symmetric distribution. The net sum over \(2L\) steps vanishes. The integrated walks are periodic with period \(2L\), and every required cell difference has exactly its original displacement distribution. The deterministic separation inequalities are unchanged.

Thus a uniform shift of this construction in a physical period \(2LP\) has the required full table. All mixing weights are computable rationals, and their dependence on \(x\) comes only from the two independent periodic marking choices. This proves the witness assertion.

Both curves now decide membership in the complement of \(B\) on an integer tail. Removing a finite set cannot make that membership recursive. Finally, complementing the occupation replaces each joint probability by \(1-2\rho+q(r)\) and preserves pair decay and the supplied period.
