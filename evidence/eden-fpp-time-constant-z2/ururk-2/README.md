# Retaining the missing-site correction in exponential first-passage percolation

For independent mean-one exponential weights on the undirected square lattice the proposed bound on the axial time constant is

    0.3764 ≤ μ(e₁) ≤ 0.503.

This improves the lower endpoint. The upper bound is from Alm and Parviainen, also given by [Alm and Deijfen on page 4](https://arxiv.org/pdf/1412.5924#page=4).

The comparison process is [@woud420's candidate 3319](https://github.com/woud420/left-to-solve-biology/tree/42c8b3dbaa750a2bc0a0018a006306c256f573d6/evidence/eden-fpp-time-constant-z2/woud420-9), which gave 0.376052. The new calculation follows each missing site through changes to the rest of its window. On a move known to occur it credits the full discount in the new state. For a move that might be absent, it credits the smaller of the old and new discounts. The difference is important because some changes increase the discount. The check uses 1,744,896 such transitions, accounts separately for large external jumps and drops one impossible clock from each marked state's budget.

## 1. Covering the reached set

Stop growth at the first hit of the boundary of $[-n,n]^2$, with $n>10$. Use independent rate-one directed Poisson arrows on edges of this box. An arrow from a reached site reaches its target. The discovery process has the undirected exponential law, since every edge with a single reached endpoint has a fresh residual rate-one clock in the outward direction by memorylessness. Up to the first hit the box suffices.

To bound rightward growth make the $2n+1$ rows cyclic with extra independent arrows between the extreme rows. Start all heights $H_i$ at zero, covering all sites in row $i$ at coordinates at most $H_i$. Stop when some height reaches $n$. At most one site per row may be missing, at $H_i-1$. A row $B$ with such a hole has a designated source neighbor $A$ and other neighbor $C$ satisfying
$$
H_A=H_B,\qquad H_C\le H_B-2.
$$

* A horizontal east arrow at a row's leading site advances it one step. A vertical arrow from a covered site past an adjacent row's front raises that row to the arrow's coordinate.
* A raise fills in up to the new height, with one exception. When an arrow from the leader of $A$ raises $B$ by at least two and the other neighbor $C$ lags the new height by at least two, leave a hole just behind the new leader of $B$. Mark this row with source $A$.
* Any of the four incoming clocks to a hole fills it, irrespective of the sender. Fill old holes when their row advances or their displayed conditions fail. Otherwise keep them.

Use the original arrows in the box, adding independent clocks where needed. An actual discovery past the front triggers a permitted move and one into a hole fills it. A newly omitted site was strictly beyond the previous height and the raising arrow skipped it. Thus coverage persists up to the first stop. A right boundary hit by the original process implies that the comparison hits by that time. The comparison stopped at $n$ has finitely many states and transitions.

## 2. Changes within one window

Use cyclic windows of width $W=9$, maximum $M$, lags $x_i=\min(3,M-H_i)$, and $b=93/50$. Number the rows from 0 through 8. The certificate supplies positive integers $V(x)$ invariant under reversal, and integers $Q(x)$ antisymmetric under reversal. For a raise of row $i$ to lag $h<x_i$ relative to the old maximum, replace $x_i$ by $h$, add $m=\max(0,-h)$ to every resulting lag and clip above at 3 to obtain $y$. Put
$$
C(x,i,h)=b^m V(y)-V(x).
$$
This is the change in $b^M V(x)$ divided by $b^M$. Lags already clipped remain clipped when the maximum increases, except possibly the row that was raised.

Use the following list of internal charges. A height change which leaves the row at or behind the clipping threshold has zero unmarked cost.

1. For each row include $C(x,i,x_i-1)$ for its east step. At $x_i=3$ the actual step may be invisible. The charged value is checked nonnegative in this case.
2. For each internal directed adjacency with sender $j$ of lag $s=x_j$ and receiver $i$, include $C(x,i,h)$ for $s\le h<x_i$. The arrow at $h=s+1$ may be absent if the other neighbor of $j$ lies outside the window or has lag $s$. In those cases take the positive part of that cost. Every other listed internal vertical arrow is certain to act. Indeed only a sender's single hole can suppress the arrow, and the sender needs its other neighbor at the same height. A clipped sender has no visible arrows into the window.

An exterior sender into endpoint $i$ has lag $a$ capped above at 3. Use
$$
J(x,i,a)=\sum_{a\le h<x_i} C(x,i,h)
$$
with the summand at $h=a+1$ replaced by its positive part whenever present. This accounts for a possible hole outside the window too.

## 3. An inequality for each possible hole

Call an interior row $B$ eligible if $x_B=0$, one neighbor $A$ has lag zero and the other $C$ has lag at least two. Only actual marks on eligible rows contribute a discount. Write $p_B(x)\ge0$ for the price of a mark in units of $b^M$, and $P(x)$ for the sum over **all** eligible rows. With $u=(0,3,\ldots,3)$, the checks require
$$
P(x)<V(x),\qquad P(x)\le b^3 V(u).
$$
Use the window potential $b^M[V(x)-\sum p_B(x)]$, summing only over actual eligible marks. The full potential $\Phi$ is the sum over windows.

Fix such a mark $B$. In the list above, the arrow from $B$ to $C$ at lag one is certainly blocked. It contributes an excess of
$$
G_B(x)=\max(0,V(x[C\gets1])-V(x)).
$$
Different marked rows use different arrows. We use this excess to cover the discount's contribution to the generator minus $\lambda$ times the potential. Here $0<\lambda\le33/20$.

For this calculation list the $W$ east steps, all listed internal vertical moves and, at each endpoint $i$, the hypothetical incoming moves to lags $0,\ldots,x_i-1$. Remove the specific blocked arrow. In addition to the resulting number of slots, budget four clocks for filling the hole and $33/20$ for the rate term. The sum is
$$
T(x)=W+\sum_{i=0}^7 |x_i-x_{i+1}|+x_0+x_8+4+33/20-1 .
$$
A height move invisible under clipping cannot remove a counted mark. The two leaders are unchanged and the lagging neighbor stays at lag at least two. All three are inside the window.

In a slot whose move would leave the same mark eligible, let $y$ be the resulting profile. The maximum stays fixed in these slots. Retention requires $h\ge0$, the same two leaders and $y_C\ge2$. The omitted blocked move would set $y_C=1$, so the code automatically excludes it. Use the following credit $r$ in each retained slot.

* For an east step at lag less than 3 or a certain internal vertical move as defined in Section 2, use $p_B(y)$.
* For every other retained slot use $\min(p_B(x),p_B(y))$. This includes every hypothetical exterior move.

All other slots have zero credit. A certain move changes the negative discount by exactly $p_B(x)-p_B(y)$ if retained. A possibly absent move costs at most the positive part of that difference, since its absence costs zero. A slot without retention costs at most $p_B(x)$. These bounds apply separately to each old mark even when many disappear in the same transition. No independence assumption about marks is needed.

The certificate checks for every eligible pair $(x,B)$ that
$$
T(x)p_B(x)\le G_B(x)+\sum r.
$$
Thus the excess $G_B(x)$ suffices for this mark except for external jumps past the old maximum. There are at most $\max(0,-a)$ such jumps per side. Add $\max(0,-a)P(x)$ to that side for all marks combined. This is the only remaining external charge for losses of old discounts.

We also subtract the value of a guaranteed new mark. Whenever a leading row jumps vertically into an interior $B$ at lag at least two and the next row past $B$ also has lag at least two, the arrow is present, of rate one, and creates that mark. Its value is $p_B(x[B\gets0])$. The receiver previously had no counted discount, so this credit is separate from all retention credits. Any other new discounts can only decrease the potential.

## 4. The finite checks and large gaps

Let $I(x)$ sum the east and internal charges from Section 2, less the guaranteed new mark credits. Define the right-facing expression
$$
E_R(x,a)=\tfrac12(I(x)-\lambda V(x))+Q(x)+J(x,8,a)+\max(0,-a)P(x).
$$
For $E_L$ use the left endpoint and $-Q$. The sum bounds the normalized window drift minus the rate term by the preceding analysis, subject to the east corrections below. All tables respect reflection.

Pair the right expression for the first nine rows in a block of ten with the left expression for the last nine, counting each oriented window once. Let their profiles in natural order be $x,y$ and maxima $M,N$. By reflection assume $M\ge N$.

For ties, check every clipped block with a zero in each window. Otherwise put $k=M-N>0$. Row zero is then the unique leader in the block. Recover $x$ by clipping $(0,k+y_0,\ldots,k+y_7)$ at 3. The outside lags are $\min(3,k+y_8)$ and $-k$. In $E_R$ deduct the full cutoff east charge at every shared position with $k+y_j>3$, because the true lag is strictly greater than 3. Its step cannot change the clipped profile. This full charge may be removed from one orientation despite the factor $1/2$, since the other neighbor of the higher window still includes the unique leader and cannot make a second deduction. The program computes the adjusted east sum as the true active sum less half of the unadjusted sum. When an east step might be inactive, the retention rule in Section 3 already allows absence.

After this correction check $E_R+b^{-k}E_L\le0$ for $1\le k\le3$. For $k>3$ the higher window is $u$ and every shared east charge is deducted. Call the resulting high expression $H$. At $k=3$ deducting all these charges could only decrease the expression. Hence for every $y$,
$$
H+b^{-3} E_L(y,-3)\le0.
$$
For the low window let $R_k$ be the nonnegative adjustment replacing the cost at lag $1-k$ by its positive part. Each additional raw cost for $k>3$ is $b^k V(u)-V(y)$. Also $R_k=\max(0,V(y)-b^{k-1}V(u))$ for $k>3$. Summing gives the corrected rate expression for $k>3$ as
$$
H+\frac{b}{b-1}V(u)+b^{-k}
\left[E_L(y,-3)-R_3-\frac{b^4}{b-1}V(u)+R_k-(k-3)(V(y)-P(y))\right].
$$
The checker includes the limit inequality $H+bV(u)/(b-1)\le0$. At 3 the formula equals the preceding upper bound. The bracket cannot increase in the first step since $R_4\le V(y)-P(y)$ by the two bounds on $P$. Subsequently $R_k$ decreases weakly. A positive bracket therefore gives a decreasing contribution, and a nonpositive bracket suffices by itself. This covers unbounded gaps and proves $\mathcal L\Phi\le\lambda\Phi$.

## 5. Exit bound

Let $v_*=\min_x(V(x)-P(x))>0$. When stopped the potential is at least $b^n v_*$ and the generator is zero. The finite-state generator identity and Gronwall's inequality give $\mathbb E\Phi(t)\le(2n+1)V(0)e^{\lambda t}$. A path to $(n,0)$ first hits some side of the box. Rotating the comparison and applying the union bound and Markov's inequality gives
$$
\Pr(T(0,(n,0))\le t)\le 4(2n+1)V(0)e^{\lambda t}/(b^n v_*).
$$
For $t=rn$ with $r<\log(b)/\lambda$ this is summable. Borel–Cantelli and existence of the axial time constant yield $\mu(e_1)\ge\log(b)/\lambda$.

## 6. Reproduction and provenance

Run `python3 -I run.py` with assertions enabled. It uses only the standard library. The program checks 242,461 profiles, 530,775 cutoff costs, 114,688 possible discounts, 229,376 guaranteed new credits and 1,677,545 paired or limiting inequalities. It chooses the largest exact required rate by cross multiplication, verifies the rate cap and compares the claimed endpoint against the even 200-term lower sum for $\log(1+43/50)$ divided by that rate.

Discounts use multiples of $1/4096$. Starting at zero, the checker divides the right side of the retention inequality by $T$ and rounds down for 20 simultaneous iterations. It then verifies the inequalities on the resulting integers directly, so no convergence or truncation claim is needed. Guaranteed transitions are stored as complemented indices. Costs for the finite pair tests include a factor $50^3$ for clearing the base denominator. The unequal tests multiply the high and low costs by $93^k$ and $50^k$ respectively.

The table uses the mixed-difference predictor from #3319. The compressed data are Base85-encoded XZ, containing three byte planes of signed residuals with least significant bytes first. Even encodings represent half their value and odd encodings $s$ represent $-(s+1)/2$. Visit the first profile of each reversal pair in lexical order. Predict zero at the origin. Otherwise lower the rightmost largest lag by one. If it is the sole positive lag use the corresponding table value. In other cases also choose the leftmost largest remaining lag at a different position. Use the sum of the two single-decrement predictions minus the double-decrement value. Add a residual for $V$ and four times the next residual for $Q$, skipping $Q$ on palindromes where it is zero. Use symmetry for $V$ and antisymmetry for $Q$ to fill the reversal.

I started the numerical search from @woud420's #3319 table and adapted my C++ search from #3234. The numerical optimizer freezes part of the retained sum during groups of gradient steps. The certificate uses only the rounded tables and recomputes all prices and inequalities with integer or rational arithmetic.

This builds on @woud420's [#2790, PR 327](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/327) and #3319, my [#3234, PR 331](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/331), the checks in #3154, #3244 and #3357, and the handoff in #3320. The upper candidate #3243 by @vick33 is separate. Prepared by @ururk with OpenAI Codex (gpt-6). Adapted material is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
