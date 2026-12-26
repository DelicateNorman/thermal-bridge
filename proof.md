# When a bridge beats every stack

**A threshold for passive Fourier rectification**

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Equal contributions / 26 December 2026 / Newly posed problem

A rod is reciprocal at fixed temperature. A network of rods need not carry the same heat current when the two reservoirs are swapped. Even if each rod has a prescribed conductivity curve, both its geometry and the way the rods meet matter.

Take the three curves in Chenyang Lv's preprint [1, Appendix C, (43)]. We ask whether a **finite network** can carry **more than 4.52 times** as much heat one way as the other. The values of the curves, the hot and cold temperatures, the rod geometries and every connection must stay fixed during reversal.

Our bounds for the supremum $R_*$ are
$$
  4.503066 < R_*\ \le\ \frac{9093294719}{1999994000}<4.546661 .
$$
The lower construction uses sixteen rods. Using at most two materials or requiring a two-terminal series-parallel circuit gives at most 4. Both restrictions must be lifted to explain the gain.

![](bridge.png){width=100%}

Left: a small example already breaks 4. The number on $HJ$ also applies to $JQ$. Right: each point is one node of the larger example. Straight segments indicate connectivity, not the temperature profiles inside the rods. The plot uses the stretched coordinates of §2.

\newpage

# 1. What is held fixed

Let $\theta$ be the normalized physical temperature, with cold 0 and hot 1. The dimensionless scalar conductivities are

$$
\begin{array}{c|rrr}
 & [0,16/21) & [16/21,17/21) & [17/21,1]\\ \hline
 A&1&1&1\\
 B&1&64&1\\
 C&1&64&64
\end{array}
$$

Use any finite connected undirected graph with distinct terminals $H,D$. Parallel rods are allowed. Rod $e$ has material $\ell_e$ and finite geometry factor $g_e>0$ (area divided by length). Its current from endpoint $i$ to $j$ is
$$
    g_e\left[K_{\ell_e}(\theta_i)-K_{\ell_e}(\theta_j)\right],
    \qquad K_\ell(s)=\int_0^s k_\ell(t)\,dt .
$$
This is the integral of the one-dimensional steady Fourier equation for a laterally insulated homogeneous rod. Values exactly at the two jumps do not affect the answer. Nodes are isothermal, with perfect contact and no heat source. The sum of outgoing currents at each nonterminal is zero. No other reservoirs, loads or changes of state are permitted.

Set $(\theta_H,\theta_D)=(1,0)$, then $(0,1)$. Let $I_+,I_-$ be the respective positive currents out of the hot terminal. Write $R=I_+/I_-$. Naming the terminals in the other order just takes the reciprocal.

**Question.** Is there a network with $R>113/25$? Equality does not suffice. A negative answer must apply at every finite size with arbitrary positive real geometry factors. The threshold is an interior benchmark in our interval, not a predicted optimum.

The model is an ideal thermal circuit. No bound on total volume is needed: a common rescaling of all $g_e$ preserves both solutions and the ratio. We distinguish the network question from the broader optimization over continuous bodies in [1].

\newpage

# 2. Temperatures and currents

**Existence and uniqueness.** At a free node, given its neighbors, the sum of outgoing currents is continuous, strictly increasing in its temperature, nonpositive at 0 and nonnegative at 1. Its unique zero depends continuously on the neighbors by compactness. Simultaneous replacement gives a continuous map of the temperature cube into itself. Brouwer gives a steady state.

If two states differ, interchange them if necessary so the set $S$ of nodes warmer in the first is nonempty. It omits the terminals. On every edge out of $S$ the outgoing current has strictly increased, since every primitive is strictly increasing. Summing conservation on $S$ contradicts connectedness. Thus the state is unique. Multiplying all node balances, including terminal injections, by the node temperatures and summing gives a strictly positive current since every edge contribution is nonnegative and a terminal path has a strict drop somewhere.

**Coordinates.** Stretch $0,16/21,17/21,1$ linearly between successive knots to $0,1,2,3$. Use $u,v$ for the two stretched steady temperatures. Terminal pairs are $H=(3,0)$ and $D=(0,3)$. In these coordinates the derivatives of $21K_\ell$ are the physical conductivities times the respective band lengths $16,1,4$. Factor out $a_\ell$ to get
$$
\begin{array}{c|rrr|r}
\ell&[0,1]&[1,2]&[2,3]&a_\ell\\\hline
 A&16&1&4&1\\
 B&4&16&1&4\\
 C&1&4&16&16
\end{array}
$$
Write $p_\ell$ for the three slopes and $L_\ell$ for their continuous primitive vanishing at zero. Thus $21K_\ell(\theta)=a_\ell L_\ell(u)$ when $u$ is the stretched temperature of $\theta$. From here on, use $w_e=g_e a_{\ell_e}$ and currents $w_e\Delta L_\ell$, in units of $1/21$ of the original current unit. The ratio is unchanged.

Along a rod, $L_\ell(u)$ and $L_\ell(v)$ are affine in the same length coordinate. This permits the two-temperature argument even when a rod crosses a jump in one state and not the other.

\newpage

# 3. Why two materials do not suffice

Here we use the integral envelope idea of [1]. For each selected material divide its **physical** conductivity by some constant $b_\ell>0$ and multiply its geometry factor by the same constant. Let $k_-,k_+$ be the pointwise minimum and maximum of the rescaled curves. Put $P_\pm(t)=\int_0^t k_\pm(s)\,ds$.

In either steady state, using $P_+(\theta)$ as potential gives an ordinary linear resistor network at those potential values. Each effective conductance is at most $g_e b_{\ell_e}$: the ratio of the primitive difference for the rescaled curve to the potential difference is at most one. At equal temperatures just take the reference conductance. With $P_-$ the analogous conductances are at least the reference values.

Write $C_0$ for the linear conductance with the reference weights. Monotonicity follows by minimizing the sum of conductance times squared drop for unit terminal difference: the Euler equations are precisely conservation. Therefore in either direction,
$$
        C_0 P_-(1) \le I \le C_0 P_+(1)
$$
in the original units. The reference network is identical in both tests. In particular
$$
\begin{array}{c|c|rr|c}
 \text{pair}&\text{divisors in order}&21P_+(1)&21P_-(1)&R\text{ at most}\\\hline
 A,B&1,1&84&21&4\\
 A,C&1,64&21&336/64&4\\
 B,C&1,1&336&84&4
\end{array}
$$
No geometric restriction was used.

**A matching example for the two-material class.** Join $H$ to $(1,2)$ by C of weight 4, then to $D$ by A of weight 5, in the stretched convention. Along the two rods the forward flows are $4(4+16)=5(16)=80$; the reverse flows are $4(1+4)=5(4)=20$. Thus 4 is attained. This does not say that every pair attains it.

\newpage

# 4. Why series and parallel do not suffice

Consider two-terminal circuits generated recursively from rods by series and parallel composition, with no other identifications. All three materials may be used. We prove $R\le4$.

For any subcircuit with unequal endpoint temperatures the net current goes from hotter to colder by the same edge sum as in §2. Equal endpoints give the constant solution. In a series join with unequal outer temperatures, the middle temperature must be strictly between the ends: otherwise the common through-current cannot have the same sign and value on the two pieces. A parallel join shares the endpoint temperatures. By induction, orienting every child from the first parent terminal to the second gives strict temperature descent in the forward state and strict ascent in the reverse state, starting from $H,D$.

There is a path from $H$ to $D$ on which every rod has forward to reverse current magnitude ratio at least $R$. In series the ratios agree and paths concatenate. In parallel the parent ratio is an average of the child ratios weighted by reverse current, so one child suffices. This induction fails on a bridge.

Parameterize that path by $v$, increasing from 0 to 3. The coordinate $u(v)$ decreases continuously from 3 to 0, piecewise affinely. For a rod of material $\ell$ and ratio $r_e$, the integrated profiles give, away from the finitely many knots,
$$
 -u'(v)= r_e\,p_\ell(v)/p_\ell(u)\ \ge\ R/M(u,v),
 \qquad M(u,v)=\max_\ell p_\ell(u)/p_\ell(v).
$$
The three rows index the band of $u$, and the columns that of $v$, in increasing order:
$$
                 M=\begin{pmatrix}1&16&4\\4&1&16\\16&4&1\end{pmatrix}.
$$

Suppose $R>4$. On each unit interval of $v$, the integral of the corresponding column with respect to descending $u$ (positive length) must exceed 4. In column one, going from 3 to $11/4$ pays exactly 4, so $u(1)<11/4$. In column two, going from $11/4$ to 1 pays $4(3/4)+1=4$, hence $u(2)<1$. But in column three, the entire remaining range from 1 to 0 pays only 4. This is impossible. The example in §3 proves sharpness.

\newpage

# 5. A six-rod counterexample to the path bound

The key is to join two arms by a rod carrying very different fractions of their currents under reversal. Here is a small rational example. Each row in the first table lists stretched temperatures, not spatial coordinates:
$$
\begin{array}{c|rr}
 &u&v\\ \hline
 H&3&0\\
 P&21/17&2\\
 J&749/284&1\\
 Q&8/11&23/11\\
 D&0&3
\end{array}
$$
Use the following weights; the final column gives a check on individual current ratios:
$$
\begin{array}{c|c|r|r}
 \text{rod}&\text{material}&w&r_e\\\hline
 HP&C&1/5&324/85\\
 PD&B&4049/9425&132/17\\
 PQ&C&3696/9425&227/272\\
 HJ&C&913628/1762475&412/71\\
 JQ&A&913628/2403375&412/71\\
 QD&A&95947/320450&16/5
\end{array}
$$
For example, $HP$ carries 1 in reverse and $324/85$ forward. At $P$, the reverse contributions $4049/9425$ and $5376/9425$ sum to one. The forward contributions are these two numbers multiplied respectively by $132/17$ and $227/272$. Their sum is $324/85$.

Substitution gives zero imbalance at all three junctions for each state and total flows
$$
   \frac{12019756}{1762475},\qquad \frac{2676103}{1762475}.
$$
Their ratio is $4.4915147\ldots$. The path $HPD$ encounters a weak rod at the start, $HJQD$ at the end, and $HPQD$ encounters both. Even though each rod reverses flow, no directed through-path has the network ratio on every rod. The gain requires no insulating switch or local memory. This illustrates precisely which step of §4 breaks.

\newpage

# 6. Passing 4.5

We chose pairs of temperatures first and solved for the weights. The construction is small enough to reproduce without a nonlinear optimizer. Keep $H,D$ as before and prescribe
$$
\begin{array}{c|rr@{\qquad}c|rr}
 &u&v&&u&v\\ \hline
 J&621/236&1&R_1&1.266&2\\
 Q&.747&2.071&R_2&1.111&2.037\\
 Z&.706&2.108&R_3&1.003&2.073\\
 P_1&1.226&2&P_2&1.051&2.036
\end{array}
$$
All finite decimals are exact. Form these three chains, with consecutive materials as indicated:
$$
\begin{array}{c|c}
 H,J,Q,Z,D&C,A,A,A\\
 H,P_1,P_2,Q&C,A,C\\
 H,R_1,R_2,R_3,Z&C,A,A,C
\end{array}
$$
Finally connect every $P_i$ and every $R_i$ to $D$ by B. This gives sixteen rods. Solve for sixteen unknown weights by taking both balance equations at every internal node except the reverse one at $J$, and setting the reverse outward current at $H$ to $-1$.

Why can we omit that equation? For $c=u_J-2$, the two rods at $J$ have ratios $16(1-c)$ and $(17-16u_Q+4c)/(1+4(v_Q-2))$. These agree by the choice of $c$. Both reverse their flow, so forward balance implies reverse balance.

The rational elimination in **construct.py** gives the positive weights in **network.json**. The proof by substitution in **verify.py** checks all sixteen balances, including the omitted one, and gives
$$
 R=\frac{143066860276497990978059928494902}
         {31770988916401966854419269808155}
   =4.5030660094637\ldots .
$$
**Independent check.** Starting with zero interior temperatures in physical coordinates, **audit.py** successively inverts one node equation at a time, locating the operating bands. It then solves two exact linear systems on those bands and checks band membership, including endpoints. The physical reverse flow is $1/21$. Only the exact tests, not convergence of the sweeps, are needed.

\newpage

# 7. Testing every graph at once

Use the two-temperature test of [1, Appendix C, (41)–(42)]. Here we give its graph proof. Take continuous piecewise affine $F,G$ on $[0,3]^2$, with a common triangulation respecting the integer band boundaries. For each open triangle and each material put $p=p_\ell(u), q=p_\ell(v)$. Require
$$
      F_u\le0,\quad G_v\le0,\quad
      4pqF_uG_v\ge (pF_v+qG_u)^2 .
$$
These are exactly the tests for
$$
 p\dot u\,\dot F+q\dot v\,\dot G\le0
$$
for every direction $(\dot u,\dot v)$. Follow a rod from $j$ to $i$ in unit length parameter. Both $p\dot u$ and $q\dot v$ are constant almost everywhere along this rod, since the primitivized temperatures are affine. Integrating therefore gives
$$
       \Delta L_\ell(u)\Delta F+\Delta L_\ell(v)\Delta G\le0
$$
for the endpoint differences. On a segment lying in an edge of the mesh, either triangle gives the same tangential derivatives. If a temperature stays at a jump, its derivative is zero; if both do, the assertion is immediate. Isolated crossings have zero length. Multiply by $w_e$ and sum the inequalities. All free-node terms cancel. In stretched current units this yields
$$
      I_+\,[F(H)-F(D)]-I_-\,[G(H)-G(D)]\le0 .
$$
Thus a positive first bracket suffices for a ratio bound. This argument does not assume that the currents point oppositely on any particular rod.

**Relation to the continuum.** The same numerical bound applies to any pair of existing weak solutions in the perfect-contact insulated model of [1, §2]. In physical coordinates the two arguments are stretched by positive bandwise slopes $\sigma,\tau$. Since $p=21 k_\ell(\theta_+)/(\sigma a_\ell)$ and similarly for $q$, the physical quadratic form for the composed tests is the stretched one on $(\sigma\dot\theta_+,\tau\dot\theta_-)$ times $a_\ell/21$. The common refinement respects the jumps. Thus (41) applies. We need no equivalence between general bodies and finite graphs.

\newpage

# 8. An integer upper certificate

Use 84 equal subintervals in each stretched band, i.e. 252 per axis. Split every elementary square on the diagonal from upper left to lower right. The two $253\times253$ arrays in **upper.json** give common vertex values, indexed first by increasing $u$, then increasing $v$. Use the integers directly. No floating point calculation is needed to verify the certificate.

On square $(i,j)$, for $b=0,1$ set
$$
  f_u=F_{i+1,j+b}-F_{i,j+b},\qquad
  f_v=F_{i+b,j+1}-F_{i+b,j}.
$$
Use the same rule for $G$. These give the two partial derivatives divided by 84 on the lower-left and upper-right triangles, respectively. The common factor drops out. **verify.py** checks all signs and all
$$
       2\cdot252^2\cdot3=381024
$$
determinant inequalities. In these integer units the smallest slack $4pq f_u g_v-(p f_v+q g_u)^2$ is $66782960604$. The resulting upper bound is
$$
     \frac{G_{252,0}-G_{0,252}}{F_{252,0}-F_{0,252}}
        =\frac{9093294719}{1999994000}=4.54666099948\ldots .
$$
The denominator on the left is positive. **audit.py** instead uses increments of the physical primitives along one leg and a diagonal. If the quadratic values on these directions and their difference are $x,y,z$, the test is $x,y\le0$ and $(x+y-z)^2\le4xy$. The two directions are independent. This rechecks all triangles.

**Search versus proof.** We minimized the second bracket in §7 with the first set to 1 and both potentials zero at $D$. The quadratic tests are second-order cone constraints. The search in **design.py** applies a small negative diagonal tilt to the derivatives before rounding the arrays. Only the independent integer substitution certifies the bound. An optimum on this mesh, even if proved, need not be the best bound on finer meshes or the network optimum.

\newpage

# 9. What suffices for a positive answer

**Reduction.** Every strict lower bound achievable by a finite network is achievable by a simple graph of maximum degree three, including the terminals, whose rods all have the same geometry factor. The three material choices remain available. The size is not bounded by this reduction.

First approximate all physical weights by positive rationals. For fixed graph and materials, the steady temperatures vary continuously: any convergent subsequence as the weights converge solves the limiting equations by continuity of the primitives. Use compactness and uniqueness in both states. The ratio is continuous as the reverse current is positive. Thus any strict inequality survives.

Next replace every node by its own finite binary tree, one distinct leaf for each incident rod end. Put the terminal conditions on the two corresponding roots and use material A with common large integer geometry factor $L$ on every tree edge. Use a single vertex when there is just one incident rod end. Original loops, if present, are discarded. Each original rod now connects two unique leaves of different trees.

To see convergence, freeze each rod's secant conductance in the physical temperature coordinate at the actual steady state, using any allowed value at equality. It lies between $g_e$ and $64g_e$ on the old rods and equals $L$ on tree edges. The actual temperatures minimize the linear Dirichlet energy with these conductances. A trial potential constant on each tree and between 0 and 1 bounds the minimum by $64\sum_{\rm old} g_e$, independently of $L$. Every new edge drop is therefore $O(L^{-1/2})$. As $L$ tends to infinity the limiting temperature is constant on each fixed tree. Summing conservation over each tree cancels its internal currents, leaving the original equations and terminal injections. Uniqueness proves convergence, so some finite integer $L$ suffices.

Finally all physical geometry factors $g_e$ are rational. Choose one common $G$ so $G/g_e$ is an integer for every edge, for example a common multiple of their numerators. Replace that edge by $G/g_e$ consecutive rods of geometry factor $G$, all of the same material as the edge. The primitive drops add, so the replacement is exact in both states. This preserves simplicity and the degree bound. The statement concerns strict tests, not attainment of a supremum.

\newpage

# 10. A finite linear program at each resolution

A second consequence of rational approximation is that one can search over temperature pairs rather than topologies. Fix any finite rational set of pairs in the stretched square containing $H,D$. Add one nonnegative variable $w_{ij\ell}$ for every unordered pair of distinct points and every material. The two currents on a rod are **linear** in this weight since both endpoint temperature pairs are now prescribed.

Impose both node balances at each nonterminal and reverse outward current $-1$ at $H$. Maximize forward outward current at $H$. Every nonzero edge set satisfying these constraints realizes the stated ratio after discarding unused points:

* The terminals must be connected, since total outward current in each component vanishes.
* In a component with neither terminal the edge energy sum in each state must be zero. All positive edges there would thus have identical temperature pairs at their endpoints, impossible in this representation.

Conversely, in any solution with all node pairs in the set, merge coincident pairs, discard loops, add like weights and normalize by the reverse flow. This preserves the terminal injections even if a free node merges with a terminal. Thus this linear program is exact for the prescribed set. A direct rod is feasible. The finite upper bound of §8 ensures a finite optimum, and basic feasible solutions use at most $2n+1$ rods for $n$ nonterminal candidate points, by the row count.

Take nested square grids of spacing $1/j!$ for integers $j\ge1$. Their optima increase non-strictly to $R_*$. Indeed rational physical weights imply rational temperatures: on the actual closed bands the equations are rational affine equalities with rational box constraints. Any point of that polytope solves the true equations, so by uniqueness it is a singleton, necessarily rational. The same holds after stretching. Every such network is represented on a sufficiently fine grid, and §9 gives density in ratio.

A positive answer therefore has a finite rational witness. An optimum below the target on any fixed finite list of grids does not answer the question negatively. The piecewise affine test of §7 supplies a different kind of certificate: it covers the whole square, but we have not proved it is complete.

\newpage

# 11. Scope and provenance

The material data are from [1], not our invention. The preprint gives the bound $4\le R_{\rm opt}\le8093408603/1246125000$ for its perfect-contact comparison in Appendix C. Its upper test uses three subdivisions per band and the opposite diagonal, and it gives a matching-to-4 bilayer example. We reproduced all 486 matrix checks of its **critical.json**. Its other three-band example with **equal physical widths** is a different problem. We use its two-temperature certificate method and integral comparison, not an assumption that a stack is globally optimal.

The question here is the strict 4.52 benchmark for arbitrary finite circuits with the unequal widths in (43). It arose from our search for bridges, including the gap between the two verified certificates. We did not find this question stated as open in [1]. References [2,3] concern more restricted two-part devices and do not supply a universal bound for this network problem.

**Reproduction.** Use the commands in README.md. The graph proof, constructive data and upper tests stand on their own without a solver or a network connection. In addition to checking the two certificates, the scripts test the bilayer and reject modified data. The presence of a checker does not require a future negative solution to use our ansatz.

**References**

1. Chenyang Lv (cover and metadata; Chenyang Lyu on the manuscript), [Geometry-independent limits of passive thermal rectification: optimal bilayers and gains from material diversity](https://doi.org/10.21203/rs.3.rs-11058050/v1), 17 September 2026, Research Square v1. See §2, the integral envelope, and Appendix C, (41)–(45). [Supplementary archive](https://assets-eu.researchsquare.com/files/rs-11058050/v1/44bc30e69f5ab82f52511e33.zip).
2. T.-M. Shih et al., [Maximal rectification ratios for idealized bi-segment thermal rectifiers](https://doi.org/10.1038/srep12677), Scientific Reports **5**, 12677 (2015).
3. H. Sadat and V. Le Dez, [On the thermal rectification factor in steady heat conduction](https://arxiv.org/abs/1808.06593), arXiv:1808.06593.

The two bounds and reductions here are submitted for review. Neither the physical optimum for general bodies nor the answer to our finite-network threshold question follows from these calculations.
