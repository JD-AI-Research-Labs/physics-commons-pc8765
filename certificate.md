# Finite rational bounds for the axial constant

On the ordinary undirected nearest-neighbor square lattice let the edge times be i.i.d. with any law $P$ on $[1,3]$. Put
$$
 U_n(P)=\frac{\mathbb E_P T(0,2n e_1)}{2n},\qquad
 J_n=\min\{j\in\mathbb N:2^j\ge20 n\},\qquad
 r_n=\frac{\lceil\sqrt{256 n J_n}\rceil}{n}.
$$
We will use
$$
 U_n(P)-r_n\le \mu_P(e_1)\le U_n(P)\qquad(n\ge2). \tag{1}
$$
The upper bound is subadditivity. Both endpoints are rational for finite rational times and masses, since the optimizing path takes at most $6n$ edges and stays inside $[-6n,6n]^2$. The error $r_n$ is uniform over all these laws, including continuous ones for which $U_n$ need not be rational. This estimate is meant for exact specification of a distribution. It makes no claim to computational efficiency.

## 1. A lower-tail bound

For independent edge variables on a finite graph, consider a sum $X$ of minimum passage times on disjoint edge sets. Suppose minimizing paths can be chosen with at most $L$ edges in total in every configuration. Then for $s>0$,
$$
 \Pr(X\le\mathbb E X-s)\le e^{-s^2/(8L)}. \tag{2}
$$
Indeed, replacing edge $i$ by weight three gives a variable $X_i$ independent of that coordinate with $0\le X_i-X\le2$. Only the union of a chosen family of minimizing paths can have positive increments, hence $\sum_i(X_i-X)^2\le4L$.

For completeness take $\operatorname{Ent}(Y)=\mathbb E(Y\log Y)-\mathbb E Y\log\mathbb E Y$ and use subscripts for single-coordinate expectations holding the rest fixed. Tensorization gives $\operatorname{Ent}(Y)\le\sum_i\mathbb E\operatorname{Ent}_i(Y)$. This follows by splitting off one coordinate, using the identity $\operatorname{Ent}(Y)=\mathbb E\operatorname{Ent}_i(Y)+\operatorname{Ent}(\mathbb E_iY)$ and convexity of entropy to pass each other coordinate's entropy inside the average. That convexity follows from joint convexity of $y\log(y/a)-y+a$ in $(y,a)$ evaluated at $a=\mathbb E y$.

Apply this to $Y=e^{-\lambda X}$, $\lambda>0$. In each conditional entropy use
$$
 \operatorname{Ent}_i(Y)=\inf_{a>0}\mathbb E_i[Y\log(Y/a)-Y+a]
$$
and take $a=e^{-\lambda X_i}$. With $h_i=\lambda(X_i-X)$ this gives
$$
 \operatorname{Ent}(Y)\le\mathbb E\!\left[Y\sum_i(h_i-1+e^{-h_i})\right]
 \le2\lambda^2 L\,\mathbb E Y.
$$
Thus the derivative of $\lambda^{-1}\log\mathbb E e^{-\lambda X}$ is at most $2L$. Integrate from zero and use exponential Markov with $\lambda=s/(4L)$ to obtain (2).

## 2. Crossings at prescribed heights

Choose a shortest path from zero to $Nn e_1$. Its length is at most $3Nn$. In each strip $jn\le x_1\le(j+1)n$, $0\le j<N$, take the segment from the last visit to its left boundary before the **first** visit to its right boundary, through that first visit. The segments occur in order and have internal vertices strictly inside their strips. Record the entry and exit heights in order as $2N$ integers. The sum of the absolute increments, starting at height zero, is at most $3Nn$. The number of possible lists is at most
$$
 2^{2N}\binom{3Nn+2N}{2N}\le(20n)^{2N}
$$
by stars and bars and $\binom{a}{b}\le(ea/b)^b$.

For each **fixed** such list, let $X$ be the sum of strip minima with these endpoints and only internal vertices strictly inside the respective strips. The edge sets are disjoint, since no vertical boundary edge is used. There is a path with $n+|h'-h|$ steps for entry and exit heights $h,h'$, placing all vertical steps at an interior column ($n\ge2$). Thus the total length of minimizing paths is at most $3(Nn+3Nn)=12Nn$. Each problem may accordingly be restricted to a deterministic finite box.

Each expected strip cost is at least $n U_n(P)$. In fact the unrestricted expected cost to $(n,h'-h)$ has this lower bound, since concatenating two unrestricted displacements $(n,h'-h),(n,h-h')$ gives the comparison by reflection, translation and the triangle inequality. No independence is required in that comparison.

For the recorded list the real passage time dominates its strip sum. Consequently a union bound and (2) give
$$
 \Pr\{T(0,Nn e_1)\le Nn(U_n(P)-r_n)\}
 \le \exp\{N(2\log(20n)-n r_n^2/96)\}.
$$
The coefficient of $N$ is strictly negative. Let $N$ tend to infinity at fixed $n$, using the subadditive limit. This proves (1).

Two useful consequences are immediate. The axial constant is continuous under weak convergence on $[1,3]$, since every $U_n$ is a bounded continuous finite-product expectation and the convergence is uniform. If two one-edge laws admit a coupling with pointwise discrepancy at most $\epsilon$, their $U_n$ values differ by at most $3\epsilon$, by using the same candidate path on the two arrays and then interchanging them.
