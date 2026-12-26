# A fixed-mean rational atomic law with axial time constant 63/32

**Constructive answer to [Physics Commons PC-8765](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8765) under the algorithmic meaning of explicit.** On the ordinary undirected nearest-neighbor square lattice the i.i.d. law below has
$$
 \boxed{\quad\mathbb E\tau_e=2,\qquad
 \lim_{n\to\infty} T(0,n e_1)/n=63/32\quad}
$$
almost surely and in mean. All edge times are rational in $(1,3)$. Their possible values are given in advance. Every individual atom has a positive **dyadic rational** mass specified by a finite recursion with an a priori bound on the boxes it uses. There is no unknown real parameter, optimization over infinite paths, equality test on limits or rescaling by a time constant in the definition.

The qualification matters. This is an inverse construction with a closed-form answer. The masses use very large **finite** combinatorial sums. It supplies no exact evaluation for a familiar preassigned law such as the exponential. [Auffinger, Damron and Hanson, Question 1](https://arxiv.org/pdf/1511.03262#page=11) explicitly discuss the meaning of determining the constant. We give all details of the sense achieved here.

## The distribution

For amplitude $a\in[0,1]$ let $P_a$ put equal probabilities at $2-a$ and $2+a$. Use
$$
 \eta=2^{-256},\quad a_i=2^{-i-5},\quad b_i=1-a_i
 \quad(i=1,2,\ldots),\qquad c=63/32.
$$
The background, of mass $\eta$, is
$$
 B=\eta\sum_{i\ge1}2^{-i-1}(P_{a_i}+P_{b_i}).
$$
Start with unassigned mass $R=1-\eta$ and an empty finite measure $D$. At step $k=1,2,\ldots$, perform the following **once**, moving on to step $k+1$ even if no assignment is made.

1. For $x=0,1/2,1$ in this order form
$$
 D_x=D+\frac R2[(1-x)P_{a_k}+x P_{b_k}].
$$
Use $B_k$ equal to the first $k$ terms of $B$ plus $\eta 2^{-k-1}(P_0+P_1)$. For $j=0,1$ form the finite probabilities $Q_{x,j}=B_k+D_x+(R/2)P_j$.
2. Set $n=k+1$. For any finite probability $Q$ used here, sum over all labelings of the undirected edges within the integer square $[-6n,6n]^2$ by its atoms. Multiply the probability of each labeling by the minimum sum of labels along any simple path in the square from zero to $(2n,0)$. Add the products and divide by $2n$. Call the result $U_n(Q)$. Define
$$
 r_n=\frac{\lceil\sqrt{256n\lceil\log_2(20n)\rceil}\rceil}{n},
 \qquad e_k=3\cdot 2^{-k-6}.
$$
3. Use the first $x$ for which both rational tests hold:
$$
 U_n(Q_{x,0})-r_n-e_k>c,\qquad
 U_n(Q_{x,1})+e_k<c.
$$
If such an $x$ exists, replace $D$ by $D_x$ and halve $R$. Otherwise keep $D,R$.

The answer is $F=B+\sum_{k\ge1}(D^{(k)}-D^{(k-1)})$ where $D^{(k)}$ denotes $D$ after step $k$. Each of its four individual atom masses at $2\pm a_k,2\pm b_k$ is its background mass $\eta 2^{-k-2}$ plus half of any additional amplitude mass assigned at step $k$. Later steps cannot change it.

In particular computing the mass of a specified atom at index $k$ uses only integer and rational operations on explicitly bounded objects. The largest square has side $12(k+1)+1$ vertices. It has at most $4k+3$ available labels per edge. One can enumerate paths of at most $6(k+1)$ steps at the last stage, and analogously before. There is no requirement to reach the next successful test in order to know a given mass.

## Why this works

The [finite estimate](certificate.md) brackets the axial constant for every law on $[1,3]$ between $U_n-r_n$ and $U_n$. It proves weak continuity there. Also $B_k$ can be coupled to $B$ on the same mass with discrepancies at most $2^{-k-6}$ by moving the two tails to amplitudes zero and one. Consequently the tests certify strict inequalities for the **true** background with the same $D_x$ and remaining mass.

We maintain the strict bracket
$$
 \mu(B+D+R P_0)>c>\mu(B+D+R P_1), \tag{2}
$$
writing $\mu$ for the axial constant. At a successful step this follows from the tests, and at any other step it is unchanged.

**Initial bracket.** At the left endpoint mark each edge drawn from the background. For a fixed simple path of length $l$ the chance that at least $l/64$ of its edges are marked is at most $2^l\eta^{l/64}$. There are at most $4^l$ such paths from zero. The product is at most $2^{-l}$, so almost surely every sufficiently long simple path costs at least $(2-1/64)l$. This exceeds the required lower bound per unit displacement.

At the right endpoint compare two edge-disjoint paths to $(5,0)$, the straight one and the one going up one step, across five and down one. Their mean straight cost is ten. The expected saving from using the cheaper path is the expectation of the positive part of straight minus detour cost. Conditional on all twelve edges coming from $P_1$, the difference has law $2K-12-4$ for $K\sim\operatorname{Bin}(12,1/2)$. The expected saving divided by five is therefore at least
$$
 \frac{(1-\eta)^{12}}{5\cdot 2^{12}}
       \sum_{j=0}^{12}\binom{12}{j}(2j-16)_+>1/32 .
$$
Subadditivity proves the strict upper comparison. This verifies (2) initially.

**No permanent stall.** Suppose after some step $D$ and $R>0$ were fixed forever. Consider
$$
 h(y)=\mu\!\left(B+D+R[(1-y)P_0+yP_1]\right)\qquad(0\le y\le1).
$$
It is continuous and strictly decreasing. For strictness we use [van den Berg–Kesten and Marchand, as stated in Theorem 2.12 of the survey](https://arxiv.org/pdf/1511.03262#page=13). In dimension two, strictly increasing variability in their sense strictly lowers the axial constant here. Increasing $y$ replaces positive mass at the mean by the equal split at one and three. This decreases or preserves every increasing concave expectation by Jensen, and the laws differ. All times are at least one, in particular there is no atom at zero.

By (2) the unique $y$ with $h(y)=c$ belongs to $(0,1)$. The three open intervals $(x/2,(x+1)/2)$ for $x=0,1/2,1$ cover $(0,1)$. For a corresponding $x$, the limiting proposed endpoints at stages $k\to\infty$ have constants $h(x/2)>c>h((x+1)/2)$, since $a_k\to0$, $b_k\to1$ and $B_k\to B$. The error $e_k+r_{k+1}$ tends to zero. Therefore that candidate passes eventually, contradicting permanent stalling.

There are infinitely many successful steps. The remaining mass tends to zero geometrically in their number. Hence $F$ is a probability law, and the two laws in (2) tend to $F$ in total variation. Continuity from the finite estimate forces $\mu(F)=c$. The mean is two since every symmetric pair has that mean. All target atoms have positive mass and the only accumulation points are $1,2,3$, none of which has an atom. This also shows why the construction fixes the scale independently of the answer.

The same recursion gives different laws on exactly this set of atoms, all of mean two, if $c$ is replaced by any rational strictly between the two elementary initial bounds. The endpoint comparison proof is unchanged.

## Reproduction

[The finite bound](certificate.md) and the formulas above give the proof. [Reference code](law.py) implements the finite sums and exact comparisons, with [small checks](checks.txt) described in the [research notes](log.md). The exhaustive sums are intended as a finite specification. Computing the first nontrivial large-box correction by brute force is impractical.

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
