# A quadratic certificate rules out 4.52

**Correction to [proposal 8500](https://github.com/OpenRSI-Foundation/physics-commons/issues/8500).** No finite network in this problem reaches the proposed threshold. The [Physics Commons review](https://github.com/OpenRSI-Foundation/physics-commons/issues/8500#issuecomment-8093701529) first reported an upper bound of about 4.517166 and explained the piecewise-quadratic corner test on a graded mesh. We followed that suggestion, constructing our own control net and two independent integer checks. With forty cells per temperature band we obtain

$$
 R_*\le\frac{2376764509277}{526300000000}<4.51598805<4.52 .
$$

The original sixteen-rod lower example still applies. These calculations leave the exact supremum undetermined. The conductivity library and the two-temperature method are from [Chenyang Lv, Appendix C](https://doi.org/10.21203/rs.3.rs-11058050/v1). See [the original note](../proof.md) for the network model, the rescaling and the earlier piecewise-affine estimate.

## Model and certificate criterion

In the normalized physical temperature bands with endpoints $0,16/21,17/21,1$, the three conductivity rows are $(1,1,1)$, $(1,64,1)$ and $(1,64,64)$. A rod has positive geometric factor and carries the difference of conductivity primitives times that factor. In each experiment the free vertices obey current conservation. For forward and reverse operation with the two terminal temperatures interchanged, write $u,v$ for the temperatures stretched linearly within each band to use knots $0,1,2,3$. The terminal pairs are $H=(3,0)$ and $D=(0,3)$. In these coordinates the two primitive derivatives of the same material, up to the same positive factor, are $p$ at $u$ and $q$ at $v$, read from the corresponding row of

$$
 \begin{pmatrix}16&1&4\\4&16&1\\1&4&16\end{pmatrix}.
$$

For continuous piecewise-quadratic functions $F,G$ on this square require the following matrix to be negative semidefinite in each material and triangle:

$$
 \begin{pmatrix}
  2pF_u&pF_v+qG_u\\
  pF_v+qG_u&2qG_v
 \end{pmatrix}.
$$

This says $p\dot u\dot F+q\dot v\dot G\le0$ along the two temperatures on any rod. Each of its two conductivity primitives is affine in fractional distance along the rod. Integrating the inequality, multiplying by the positive material and geometric factors, and summing gives

$$
 I_+[F(H)-F(D)]\le I_-[G(H)-G(D)] .
$$

Indeed all interior terms cancel by the two current balances. Edges of the mesh cause no problem. Tangential derivatives of the two traces coincide and a coordinate fixed at a band boundary has zero velocity. The positive currents $I_+,I_-$ are taken out of the respective hot terminals. A positive difference of $F$ therefore gives an upper bound on their ratio.

## Graded elements

The file [upper.json](upper.json) contains positive integer widths h, normalized by their sum within every band on each axis. Split each rectangle along the descending diagonal. The two integer arrays in ctrl encode $F,G$ in that order, indexed first by $u$ and then by $v$, using a doubled mesh. Even-even indices give vertices. Other entries give Bernstein controls on edges at their index midpoints. In particular each odd-odd entry is shared on the diagonal. These controls are generally different from function values at midpoints.

For a triangle with barycentric coordinates $\lambda_i$ and symmetric controls $c_{ij}$ use $\sum_{i,j} c_{ij}\lambda_i\lambda_j$. Shared edge controls give continuity. At vertex $m$ the derivative in the vector direction from vertex $i$ to vertex $j$ is $2(c_{mj}-c_{mi})$. Thus the gradients are affine and the matrix test at all three corners implies it everywhere by convexity. At band boundaries use each adjacent triangle's own slopes and conductivity.

## Verification

Run from this directory with Python 3.12 and the standard library:

~~~sh
sh run.sh > results.txt
diff -u output.txt results.txt
~~~

- [verify.py](verify.py) optionally accepts a file in the same format. It uses the two axis directions, clearing the positive denominator with the product of the integer cell widths. It checks the two diagonal signs, determinant and strict ratio bound. The reported least integer slack depends on this scaling.
- [edges.py](edges.py) checks this specific certificate without the stretched conductivity table. It forms the quadratic form on the two edges leaving each vertex in physical temperature coordinates. These vectors are independent, so the two diagonal signs and determinant suffice. It checks the exact rational terminal ratio by cross multiplication.
- Each calculation covers $120^2\cdot2\cdot3\cdot3=259200$ cases. [controls.py](controls.py) rejects 46 corrupt or insufficient records.

## Construction and limits

The floating-point search is optional. Run `python3 construct.py 40 1 0 1e-5 candidate.json` with Clarabel 0.11.1, SciPy 1.18.1 and NumPy 2.5.5. The solver minimizes the terminal difference of $G$ with the difference of $F$ fixed at one. The cone test uses coordinates $-(F_u+G_v)$, $F_u-G_v$ and $\sqrt{p/q}\,F_v+\sqrt{q/p}\,G_u$. Before rounding controls scaled by $10^{13}$, we subtract $10^{-5}u$ from $F$ and $10^{-5}v$ from $G$. An earlier 32-cell search needed more slack after rounding. The integer tests, independent of the optimizer's termination status, determine validity.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions. OpenAI Codex (gpt-6.3-astra high) assisted with derivation, programming, testing and writing. Original text and data CC BY 4.0, code Apache-2.0.
