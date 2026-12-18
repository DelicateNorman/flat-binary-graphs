# Flat binary graph geometries in degree eight

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
18 December 2026. Equal contributions. Submitted for review.

**Theorem.** A finite connected simple undirected 8-regular graph satisfying the two tests below has even order. Consequently any counterexample to Shahn Majid's odd-order conjecture for flat quantum Levi-Civita connections on graphs over $\mathbb F_2$ must have degree at least 12. The proof does not require an order cutoff or a computer search.

### 1. Which geometry is being tested?

We use the graph formulation of [Majid, arXiv:2611.39915v1](https://arxiv.org/abs/2611.39915v1), Theorem 4.1 and Lemma 4.2, for the minimal differential calculus $\Omega_{\min}$. Write $N(x)$ for the open neighbourhood, $A$ for adjacency, and $T(v,y,c)=|N(v)\cap N(y)\cap N(c)|$. The two tests are:

1. Every two **distinct** vertices have even codegree, i.e. an even number of common neighbours. This is the co-Eulerian condition.
2. For each ordered choice of edges $xy$ and $bc$, the following value in $\mathbb F_2$ is constant as $v$ runs through $N(x)\cap N(b)$:
$$
 [v=y]+(1+[v=c])\big(T(v,y,c)+A_{xc}\big). \tag{1}
$$
Here brackets denote indicators. Edges may coincide, in either orientation, and $b=x$ is allowed. This is Majid's flatness criterion (4.3) for the inner co-Eulerian geometry.

For odd order greater than three, a flat connection not already accounted for by the cycle theorem must be of this latter type. Majid's Proposition 4.4 forces regularity and degree divisible by four at odd order; Corollary 4.6 rules out degree four at odd order. This explains the consequence of the theorem. We will also use his Proposition 4.5 in the case where all codegrees off the diagonal are at most two.

These are digital quantum geometries, not a claim about the spacetime dimension. The test concerns vanishing of the full curvature, not of a chosen Ricci contraction or of a scalar action.

### 2. The incidence family at a vertex

Any three distinct vertices sharing a neighbour have an **odd** number of common neighbours. Indeed take that neighbour as $b=x$ in (1) and compare arguments $y$ and $v$ for distinct $y,v,c\in N(x)$. At $y$ the value is zero by even codegree, and at $v$ it is $1+T(v,y,c)$. In particular, no two vertices have the same neighbourhood: otherwise a neighbour of the two has a third neighbour and the triple would have positive even codegree.

Fix $x$ and use the eight neighbours $I=N(x)$ as labels. Take all nonempty sets
$$
 S_b=N(b)\cap I,\qquad b\ne x.
$$
Do not drop $b$ just because it is adjacent to $x$. The resulting family $\mathcal F_x$ satisfies:

- The sizes are 2, 4 and 6 (not necessarily all present). Two members at different indices are disjoint or meet in an odd number of labels, by triple parity for $x,b,b'$. Hence there are no repeats.
- A label occurs seven times, once for each neighbour other than $x$.
- A pair occurs together an odd number of times, a triple an even number of times: subtract $x$ from their respective common neighbourhoods.

In particular a pair is itself a member if and only if it is not covered by any larger member: otherwise the intersection would have size two, or the pair would have zero occurrences.

For each $i\in I$, let $L(x,i)$ count undirected simple 4-cycles using edge $xi$, chords permitted. Counting $x,i,b,j,x$ gives
$$
 L(x,i)=\sum_{S\ni i}(|S|-1)
 =\sum_{j\in I-\{i\}}\big(|N(i)\cap N(j)|-1\big). \tag{2}
$$
In particular $L(x,i)=L(i,x)$. We will use its integer value, not just its residue modulo two.

### 3. Classification when there is no six-set

If a four-set $U$ occurs, each of its four triples lies in another four-set by triple parity. Such an extension has the form
$(U-\{j\})\cup\{a_j\}$, where $a_j\notin U$. For different omitted labels the intersections already contain two labels of $U$, so their new labels must coincide. This also rules out an alternative extension of any one of the triples. Thus all five four-subsets of a fixed five-set occur.

Two distinct such five-sets would overlap in at least two labels. If their intersection has size two or three, choose four-subsets meeting in precisely two labels by retaining both common labels or by dropping the same third one. This is forbidden. If the overlap has size four, the common four-set would have two different extensions of a triple, also impossible. Therefore there is at most one such five-set.

There are two possibilities: all 28 pairs; or the five four-sets of a five-set together with the 18 pairs not covered by them. In the second case the five labels in that five-set have $L=4\cdot3+3=15$ and the other three have $L=7$.

### 4. Classification in the presence of a six-set

Suppose $U=I-\{a,b\}$ occurs. Every other member except possibly $\{a,b\}$ contains exactly one of $a,b$: it has even size and meets $U$ oddly if at all.

**The missing pair must occur.** Take the members containing $a$ but not $b$ and restrict them to $U$. Each restriction has odd size; any two have even intersection since they shared $a$. Their incidence vectors have Gram matrix the identity over $\mathbb F_2$, so there are at most six. Since $a$ occurs seven times, $\{a,b\}$ must occur, and there are exactly six restrictions. Likewise for $b$. Hence $|\mathcal F_x|=1+1+6+6=14$.

If there are $k$ six-sets, summing sizes gives 56, so the number of two-sets is also $k$. They are exactly the complements of the six-sets, by the preceding argument applied to each. The remaining $14-2k$ members have size four.

The $k$ missing pairs intersect pairwise: two disjoint pairs would leave a four-element intersection of their complementary six-sets. A pairwise intersecting family of distinct edges is a star or a triangle (if two meet at $a$ and a third avoids $a$, it must join their other ends, leaving only those three edges possible). Every four-set must split each missing pair, containing exactly one end. A triangle admits no such split and would require eight four-sets. We have a star.

Let its centre be $a$, its $k$ leaves form $B$ and the other $d=7-k$ labels form $D$. The four-sets through $a$ avoid $B$. There are $d$ of them, since $a$ lies in $k$ pairs and in no six-set. Deleting $a$ gives $d$ distinct triples of $D$, with pairwise intersection zero or two.

**Only $d=0,4$ are possible.** For $1\le d\le3$ there are too few triples. For $d=5,6$, two disjoint triples would exhaust six points, and a third triple cannot meet both in even sizes. Thus all intersections have size two. Fix two triples $\{p,q,s\},\{p,q,t\}$. If all triples contain $p,q$, at most $d-2$ are possible. Otherwise one contains $s,t$ and exactly one of $p,q$. A triple through $p,q$ must then use $s$ or $t$ as well, and every triple is inside these four points. Again there are too few.

If $d=0$, the centre has $L=7$ and each leaf $L=1+6\cdot5=31$. If $d=4$, the four-sets through $a$ are all $a$ plus three of $D$; the other four-sets must be $B$ plus one of $D$, giving all four choices. Then $a$ has $L=3+4\cdot3=15$, each of the three leaves has $L=1+4\cdot3+2\cdot5=23$, and each of the four remaining labels has $L=4\cdot3+3\cdot5=27$.

### 5. From a local classification to a global parity obstruction

Here are all possible rows. Superscripts give multiplicities; the final column counts labelled families in the local tests only.

| Numbers of sets of sizes 2, 4, 6 | Values of $L$ | Labels with $L=15$ or $31$ | Families |
|:---|:---|---:|---:|
| 28, 0, 0 | $7^{(8)}$ | 0 | 1 |
| 18, 5, 0 | $7^{(3)},15^{(5)}$ | 5 | 56 |
| 7, 0, 7 | $7,31^{(7)}$ | 7 | 8 |
| 3, 8, 3 | $15,23^{(3)},27^{(4)}$ | 1 | 280 |

The counts come from choosing a five-set, a centre, or a centre and three leaves. Only necessity of the rows is used. In particular, a labelled family meeting the tests need not extend to any flat graph.

**Propagation across a minimal edge.** Suppose $L(x,i)=7$. In (2) all seven summands of either sum are positive, so each equals one. In particular
$$
 N(i)\cap N(j)=\{x,w_j\},\qquad S_{w_j}=\{i,j\}
 \quad(j\in I-\{i\}).
$$
The $w_j$ are distinct and no member of size at least four contains $i$.

Suppose now $|S_b|\ge4$ at $x$. Fix $j\in S_b$. The distinct vertices $w_j,b$ have a common neighbour $j$ and hence another one, say $c$. Necessarily $c\notin I$, since $S_{w_j}\cap S_b=\{j\}$. Apply (1) to the edges $xi,bc$. For $v\in S_b$ we have $v\ne i,c$ and $A_{xc}=0$, so the value is exactly $A_{w_v c}$: the common neighbours of $v,i$ are $x,w_v$. This value is one at $j$ and hence one everywhere on $S_b$. It follows that $i$ and $c$ are distinct and share all $|S_b|$ vertices $w_v$. Thus at $i$ too there is a member of size at least four.

If the first row occurs, every incident edge there is minimal. By propagation *from the other end* across each such edge, none of the other rows can be adjacent to the first. Connectedness then forces the first row everywhere. This direction of propagation matters: a single minimal edge does not imply the first row.

If all vertices have the first row, all off-diagonal codegrees are zero or two. Majid's Proposition 4.5 supplies a covering from the 8-cube, hence the order divides 256. The order is at least nine, so it is even.

Otherwise keep exactly the edges with $L=15$ or $31$. This is an undirected spanning subgraph, since the edge statistic is symmetric. The last three rows give degrees 5, 7 and 1, respectively. Every vertex has odd degree in this subgraph, so the handshaking lemma proves that the order is even. This finishes the proof.

### 6. Scope

The theorem excludes degree eight even for graphs larger than the existing order exclusions. The [independent Lean project](https://doi.org/10.5281/zenodo.24733435) reports order at least 29 for a counterexample, and order at least $2r+5$ in degree $r$. We do not improve its unconditional order bound or rely on that project's formalization. Our result and Majid's divisibility condition leave degrees $12,16,\ldots$ to investigate. In higher degree the propagation argument for minimal edges still works with $7$ replaced by $r-1$, but the classification of possible rows above used eight labels. We do not have a proof of Conjecture 4.7.

### 7. Reproducibility and checks

Three constructions of the local families agree on the entire sorted list, not only the four counts. None uses a graph isomorphism package. A bit in position $i$ represents label $i$ in $\{0,\ldots,7\}$.

- **By hand:** construct exactly the four rows from the five-set, centre and leaf descriptions above.
- **Marked label:** take the seven sets through label 7 and remove it. Their restrictions are mutually orthogonal odd vectors on seven coordinates. Enumerate the resulting unordered bases with vector weights 1, 3 or 5. Fill the deficits of the other labels by selecting all remaining sets through one deficient label at a time, retaining compatible choices and testing triple parity. This generates a priori a relaxation, since pair parity is not used as a final filter.
- **Large sets:** generate every compatible subfamily of the $70+28$ possible sets of sizes four and six in a fixed increasing order of indices, testing every node including the empty one. The pairs are then forced. Check all label, pair and triple counts. This enumeration enforces all the local tests directly.

For the whole graph we also compare (1) to a test using Majid's unsimplified transport formula. For an edge $xv$ use the binary matrix
$$
 (P_{xv})_{zy}=[v=y]+(1+[x=z])A_{yz},\qquad z\in N(v),\quad y\in N(x).
$$
For each $x,b$, compare every product $P_{vb}P_{xv}$ over intermediates $v$. This is the vanishing condition in the wedge quotient in (4.1), before dropping terms independent of the intermediate. The two tests agree on all connected co-Eulerian graphs through six vertices with at least two vertices, and on 165 labelled degree-seven examples with sixteen vertices.

The supplied counterexample checker does not exclude degree eight by assumption. For example, an explicit negative test uses the nonzero vectors of $\mathbb F_2^4$, joined when their standard symplectic pairing is one. It is connected of odd order, degree eight, with every distinct pair having four common neighbours. Despite these properties it fails the curvature test. To see the failure, take independent vectors $e_1,e_2,e_3$ of the coordinate basis: three independent affine pairing conditions leave two common neighbours, contradicting triple parity.

These checks test the formulas, not an extrapolation to arbitrarily large graphs. The parity argument in Sections 2 through 5 is independent of them.
