# How often can geometry relaxation reverse a depth ranking?

## Scope and observable

This is a conditional result for [PC-10601](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10601). Consider a spatially homogeneous, continuously driven trap in a capture-dominated regime. Fix the temperature and positive band carrier densities $n,p$. Distinguish $m$ slow geometry basins, each with an empty state $0i$ and a charged state $1i$. At fixed basin $i$ let electron capture $0i\to1i$ have rate $a_i=n C_{n,i}>0$ and hole capture $1i\to0i$ rate $b_i=p C_{p,i}>0$. Fast coordinates are integrated out in these conditional coefficients. Allow geometry changes within charge state $z$ according to an irreducible finite continuous-time generator $s L_z$. The factor $s>0$ scales geometry rates across the defects being compared. Capture rates stay fixed. Ignore emission, direct interbasin capture and other charge states.

Let $w_{zi}$ be the unique stationary probabilities. The observable is the effective coefficient per **available** trap, e.g.
$$
C_n^{\rm eff}(s)=\frac{\sum_i w_{0i}a_i}{n\sum_i w_{0i}}.
$$
The analogous hole coefficient uses $w_{1i},b_i,p$. Electron and hole fluxes agree at stationarity, but the available fractions generally differ. An initially equilibrated capture measurement instead averages the local coefficients with the initial geometry law. These observables can differ. Even at fixed temperature the effective coefficient above may depend on the driving conditions. Below take density units with $n=p=1$ and fixed time units.

**Results.** Two such defects with $m$ basins each have at most $2m-2$ strict reversals of their electron coefficient ordering as $s$ increases. The bound is attained for every $m\ge2$, even with reversible geometry motion in each charge state, a common classical Marcus electron law on its normal branch, common reset frequencies and constant hole rate. Distinct thermodynamic depths are possible. One can exchange the carrier roles. In a separate two-basin example where the reset frequencies differ, even pointwise ordering of all corresponding electron capture rates and depths permits two reversals.

The issue matters because a fluctuating optical energy need not describe either the charge-transition free energy or the activation barrier. See [Mosquera-Lois and Walsh on the chloride vacancy in CsPbCl3](https://arxiv.org/abs/2508.14513) and the [review of defect tolerance](https://arxiv.org/abs/2408.16663). The model distinguishes these quantities. No numerical parameters here are fitted to a specific crystal.

## 1. Test for a reliable ranking

Assign each state its sum of directed spanning-tree weights, where edges point to the root and a tree weight is the product of rates. These positive sums give unnormalized stationary probabilities. Indeed, an outgoing edge added to a tree rooted at state $i$ produces a directed graph with a unique cycle through $i$. Removing the incoming cycle edge at $i$ gives a tree rooted at the source of that incoming edge. The bijection equates total weighted outflow and inflow.

A tree must use at least $m-1$ geometry edges to connect the basin labels and at least one capture edge to connect the charges. Thus the exponent of $s$ lies between $m-1$ and $2m-2$. Cancelling $s^{m-1}$ gives
$$
C_n^{\rm eff}(s)=P(s)/Q(s)
$$
with nonnegative coefficients, denominator positive for $s>0$, both degrees at most $m-1$. For defects $X,Y$ with thermodynamic depths $D_X>D_Y$, the deeper-faster ranking holds strictly on a prescribed positive speed interval exactly when
$$
B(s)=P_X(s)Q_Y(s)-P_Y(s)Q_X(s)>0
$$
there. One may check a positive value and exclude roots in the interval, for example by Sturm's method for rational inputs. Nonnegative coefficients with at least one positive entry suffice. If $B$ vanishes identically the two curves tie. Otherwise its degree proves the reversal bound, or $m_X+m_Y-2$ for unequal basin counts.

Two simpler safeguards give physical content to this test.

* If every local coefficient of $X$ exceeds every local coefficient of $Y$, averaging cannot reverse the ordering. This also applies to interval estimates of local coefficients with a strict separation.
* If local order holds only basin by basin, matched occupation laws still suffice. Write $f_i^Z=w^Z_{0i}/\sum_j w^Z_{0j}$ and $a^Z$ for the rate vector of defect $Z$. A sufficient test is
$$
\min_i(a_i^X-a_i^Y) >
 \tfrac12\|f^X-f^Y\|_1(\max_i a_i^Y-\min_i a_i^Y).
$$
This follows by adding and subtracting $f^X\cdot a^Y$ and bounding the positive and negative mass of $f^X-f^Y$. The right hand side can change when the charged geometry equilibrates differently, even if the empty-state equilibrium law is shared.

## 2. Connecting thermodynamic depth and kinetics

Let $\tau=k_B T$. For a basin-preserving electron capture define $D_i$ as the free energy released from the band edge, including relaxation of fast modes within the basin. If empty-basin Gibbs weights are $\pi_i>0$ with sum one, the charged-basin weights $q_i$ and thermodynamic depth $D$ obey
$$
D=\tau\log\sum_i\pi_i e^{D_i/\tau},\qquad q_i=\pi_i e^{(D_i-D)/\tau}.
\tag{1}
$$
This follows by lowering the free energy of basin $i$ by $D_i$ on charging and taking the partition-function ratio. A common additive depth shift translates $D$ and leaves $q$ unchanged. The thermodynamic depth lies between the extreme local depths. The full driven capture cycle need not satisfy detailed balance.

For explicit examples use the [classical Marcus barrier](https://goldbook.iupac.org/terms/view/M03702) for the fast coordinate,
$$
a_i=A_i\exp[-(\lambda_i-D_i)^2/(4\lambda_i\tau)].
\tag{2}
$$
This assumes a classical harmonic crossing and an effective prefactor that includes the electronic coupling and density. A common $\lambda,A$ gives increasing rates for $0<D_i<\lambda$. With varying couplings and reorganization energies, local ordering requires comparing $\log(A_X/A_Y)$ with the difference of the two activation barriers divided by $\tau$. Equations (1) and (2) show why a single free-energy difference cannot generally substitute for that comparison. No Marcus constraint is imposed on the second carrier. The hole capture step is a specified kinetic return, independent of thermal electron emission.

## 3. Reversible geometry reset model

At rate $s k_0$ redraw the empty geometry from $\pi$, and at rate $s k_1$ redraw the charged geometry from $q$. Here $k_0,k_1>0$ and $b_i=b>0$. Each geometry generator is reversible with its stated Gibbs weights since the equilibrium flow from $i$ to $j$ is proportional to the product of the two weights. Let $u_i,v_i$ be the distributions of the basins at successive electron and hole capture events in stationarity, i.e. the individual fluxes divided by the common total flux. Then $T_0=\sum_i u_i/a_i$ is the empty time per cycle, and the charged time is $1/b$. Dividing stationarity by the flux gives
$$
u_i-v_i=s k_0(\pi_i T_0-u_i/a_i),\qquad
v_i-u_i=(s k_1/b)(q_i-v_i).
$$
Set $\delta=b/k_1$ and $d=k_0(s+\delta)$. Eliminating $v_i$ gives $u_i=a_i(d\pi_i T_0+q_i)/(d+a_i)$. Substitution into $T_0$ yields
$$
R(s)=C_n^{\rm eff}(s)=\frac1{T_0}
=\frac{\sum_i\pi_i a_i/(d+a_i)}{\sum_i q_i/(d+a_i)}.
\tag{3}
$$
For fixed $\pi,q,k_0,k_1,b$, increasing any $a_i$ increases the numerator and decreases the denominator. A matched Gibbs law in each charge state and common reset kinetics thus preserve pointwise rate order for all speeds. As $s\to\infty$, $R\to\sum_i\pi_i a_i$. As $s\downarrow0$ the stationary limit uses $d=k_0 b/k_1$ and still depends on both reset frequencies. Freezing the geometry exactly at zero would instead lose irreducibility.

## 4. A two-basin example with pointwise depth and rate ordering

Use $\tau=0.025$ eV, $\lambda=0.8$ eV and common $A=b=1$ in rate units. Both empty distributions are $(1/2,1/2)$.

| Defect | $D_1$ (eV) | $D_2$ (eV) | $k_0$ | $k_1$ |
|---|---:|---:|---:|---:|
| X | 0.450 | 0.500 | 1 | 1000 |
| Y | 0.446 | 0.496 | 0.001 | 1 |

Both charged distributions are $(1,e^2)/(1+e^2)$. Equation (1) gives $D_X-D_Y=0.004$ eV. Both sites have faster local capture in $X$ by (2). But $d=0.001+k_0s$ differs between defects. With $\bar a=(a_1+a_2)/2$, (3) reduces to
$$
R=\frac{\bar a d+a_1a_2}{d+q_1 a_2+q_2 a_1}.
$$

| Speed | $R_X$ | $R_Y$ |
|---:|---:|---:|
| 0.001 | 0.306040016 | 0.296827740 |
| 1 | 0.277145492 | 0.296671537 |
| 1000 | 0.270467041 | 0.268247398 |

The verifier encloses the exponentials by rational Taylor sums and a geometric remainder bound. Each absolute gap exceeds 0.002. Continuity gives two distinct crossings, and Section 1 excludes any more. Agreement at both ends of a speed scan cannot certify the interior.

## 5. Sharpness at common reset frequencies and common Marcus parameters

Fix $\tau,\lambda,A,k_0,k_1,b>0$ across all basins and defects. The following construction is local in parameter space. Choose any interior base model with $0<D_1<\cdots<D_m<\lambda$ and positive empty probabilities. We show that every sufficiently small change to the constant, poles and residues of its response can be realized by varying only the local depths and empty probabilities while keeping (1) and (2).

Set $h_i=\delta+a_i/k_0$, $c_i=\pi_i a_i/q_i=a_i e^{(D-D_i)/\tau}$ and $H(s)=\prod_i(s+h_i)$. Equation (3) becomes
$$
R(s)=\frac{\sum_i q_i c_i/(s+h_i)}{\sum_i q_i/(s+h_i)},\qquad
\sum_i\frac{q_i}{s+h_i}=\frac{P(s)}{H(s)}.
$$
Here $P$ is monic of degree $m-1$ with roots $-t_j$ where $h_j<t_j<h_{j+1}$. The sum is strictly decreasing between its poles and changes sign there. Meanwhile $c_i$ decreases strictly with $D_i$ since the derivative of $\log(a_i e^{-D_i/\tau})$ is $-(\lambda+D_i)/(2\lambda\tau)$. At $s=-t_j$, subtract any constant between $c_{j+1}$ and $c_j$ from every $c_i$ in the numerator. This does not change the value there and makes the sum strictly negative. Thus all residues of the ratio are positive, and
$$
R(s)=C+\sum_{j=1}^{m-1}\frac{r_j}{s+t_j},\qquad C>0,\quad r_j>0.
\tag{4}
$$

**Local inversion.** Perturb the coefficients $C,r_j,t_j$ slightly, retaining positivity and order. Use the same symbols for the perturbed function and $P(s)=\prod_j(s+t_j)$. Near each base $h_i$, define $a(h)=k_0(h-\delta)$ and
$$
E(h)=\lambda-\sqrt{-4\lambda\tau\log(a(h)/A)}.
$$
This is the increasing inverse of the normal branch. Solve for $h_i$ near its original value using a trial common depth $D$ near its original value,
$$
R(-h_i)=a(h_i)e^{(D-E(h_i))/\tau}.
\tag{5}
$$
The unperturbed equalities follow by taking the ratio at $s=-h_i$. The left side increases strictly with $h_i$ and has positive derivative there by (4). The right side decreases strictly with $h_i$ and increases with $D$. The implicit function theorem gives smooth local solutions, still interlaced, with $\partial h_i/\partial D>0$.

Recover $q_i=P(-h_i)/H'(-h_i)$, positive by interlacing and summing to one by the leading term of $P/H$. Put $D_i=E(h_i)$ and $\pi_i=q_i R(-h_i)/a_i$. Partial fractions of $R P/H$ give $\sum_i q_i R(-h_i)/(s+h_i)$, because $R P$ is a polynomial of degree at most $m-1$. Thus (3) realizes $R$ if $\pi$ is normalized. Evaluating that fraction at $s=-\delta$ gives the normalization equation
$$
\prod_i(h_i-\delta)=R(-\delta)P(-\delta)/k_0.
\tag{6}
$$
At fixed perturbed coefficients the left side has strictly positive derivative in the trial $D$, while the right side is independent of it. Equation (6) holds at the base point, so again the implicit function theorem gives a solution for all sufficiently small perturbations. The recovered $\pi_i$ are positive and (5) enforces (1). This proves the local realization claim.

**Splitting the poles.** Take any distinct desired crossing speeds $z_1,\ldots,z_{2m-2}>0$. Define $U(s)=\prod_\ell(s-z_\ell)$ and
$$
v_i=\frac{U(-t_i)}{r_i\prod_{j\ne i}(t_j-t_i)^2}>0,\qquad
F_\epsilon(s)=
\frac{\epsilon U(s)}
{\prod_i(s+t_i)(s+t_i+\epsilon v_i)}.
$$
For small positive $\epsilon$, all poles are simple. The residues at $-t_i$ tend to $r_i$ and those at $-t_i-\epsilon v_i$ tend to $-r_i$, by cancelling the vanishing factor in each pair. The constant term at infinity is $\epsilon$. Give $X$ constant $C+\epsilon$ and the first group of residues and poles. Give $Y$ constant $C$ and the negatives of the second group of residues with their corresponding poles. Both functions tend in their parameters to (4) and can be realized by the inversion above. Their difference is exactly $F_\epsilon$ and hence changes sign at every prescribed speed.

If distinct thermodynamic depths are required and they happen to coincide, shift every local depth of $X$ up by a sufficiently small common amount. Equation (1) shifts $D_X$ by that amount. The local depths stay on the normal branch. Test signs at finitely many positive speeds separating and bracketing the roots persist by continuity, so the full number of crossings survives, possibly at shifted positions. Relabel the deeper defect if necessary. The theorem concerns exact orderings. It puts no lower bound on the size of the gaps in this general sharpness construction.

## Interpretation and limits

In a candidate material one would need independent estimates of basin free energies, local capture barriers and prefactors, geometry transitions in both charge states, and the regime in which emission can be neglected. A single fitted lifetime need not identify the local coefficients, as illustrated by the inference problem in [Simmonds et al.](https://arxiv.org/abs/2609.21545). The test in Section 1 can use such inputs if available. Varying temperature generally changes several of them, so the crossing count for a single common speed factor does not carry over to a temperature sweep. Neither example establishes a reversal in any actual lead-halide perovskite.
