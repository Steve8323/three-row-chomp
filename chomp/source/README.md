# Faster stabilization bounds for Chomp

Ordinary two-dimensional Chomp has a poison cell in the top left. A move removes a cell and all cells weakly southeast of it. We omit the suicidal move. P means a loss for the player to move.

## Results at a glance

* [A linear test for termination](STALE.md) determines whether the losing positions for bottom-row length r eventually disappear. It suffices to check through middle-row length floor((5r+4)/3). Among 1,…,R at least ceil(R/2) and at most floor((5R+3)/7) terminate. For those that never terminate the mean eventual gap is one plus the number of smaller positive lengths that terminate.
* [The sharpened period bound](WIRES.md) improves the coefficient 2/3 in the first argument below to **1/3** for three rows.
* [Finite checks](stale.py) compare 26,234 additional boards to direct play, verify 212 stopping widths through 512 and certify a joint two-step cycle through bottom-row length 240, with 141 terminated and 99 continuing lengths.

## First bound and generalization

Fix the length r of the third row and increase the length q of the second. For each q ≥ r there is at most one first-row length p ≥ q giving a P-position. Either there are no more such positions after a last q, or p−q becomes periodic. This qualitative behavior was known.

In this appendix pᵣ denotes a period. In the counting proof, pᵢ instead enumerates widths of third-row openings.

Use [Nguyen's Definition 2.5](https://aixiv.online/pdf/2611.00742#page=3). A row is stale if a target p=q occurs, after which no p ≥ q exists at larger q. Set N(r) to one past this last q and pᵣ=1. Otherwise the row is live, N(r) is the earliest q from which the gaps are periodic, and pᵣ is their least eventual period. Write Lᵣ = lcm(p₀,…,pᵣ). Row zero has N(0)=0, p₀=1. Let g(n) be the maximum order of a permutation on n letters, g(0)=1.

**For every r ≥ 1,**

    Lᵣ / Lᵣ₋₁ divides the order of a permutation on r−1 letters,
    Lᵣ ≤ ∏_{j=1}^r g(j−1),
    max_{j≤r} N(j) ≤ r + Lᵣ₋₁ ∑_{j=1}^r ((j+1)^5 + j+1).

In particular both Lᵣ and N(r) are at most

    exp((2/3 + o(1)) r^(3/2) √log r).

Here log is natural. This improves the growth order of the explicit upper bounds in [Nguyen, Main Theorem](https://aixiv.online/pdf/2611.00742#page=1), which involve a product of central binomial coefficients with log Θ(r²). The leading constant follows by summing [Landau's estimate](https://www.numdam.org/item/10.5802/jtnb.644.pdf#page=3) log g(n) ∼ √(n log n). The polynomial factor adds O(log r).

Another consequence separates the questions about periods and transients. **If the least periods of the individual live rows stay bounded, N(r)=O(r⁶).** In that case their joint period divides the lcm of a fixed finite set. More generally a polynomial upper bound on Lᵣ would imply polynomial preperiods. The unconditional result remains far above the empirical linear onset reported by [Nguyen](https://si-dan.com/lab).

The proof also gives a uniform bound across **all numbers of rows** below. No finite computation is used in the proof. This is a local research result. Priority and peer review are unverified.

## A lemma on repeatedly applying comparisons

Take any fixed finite sequence of wire permutations and pairwise binary comparisons on m bits. A comparison puts the larger bit on one designated wire and the smaller on the other. Write F for the whole sequence, xₜ₊₁=F(xₜ). There is an index a ≤ m⁵ such that **every gate acts as a fixed wiring on all iterations from a onward**. In particular xₐ₊ₖ=πᵏ xₐ for one permutation π. At every intermediate stage the bits in iteration a+k are also a fixed permutation of πᵏ xₐ.

To see this, partition iterations into blocks of B=m² consecutive iterations. Call a block bad if some gate sees both input pairs 01 and 10 during it. For each lag d=1,…,B−1 consider the Hamming distance

    D_d(t) = dist(xₜ, xₜ₊d).

It cannot increase with t. Comparisons are nonexpanding, with a drop of two if they see opposite mixed inputs in the two executions. A bad block therefore forces a strict drop in one D_d at a t within that block. Across all lags there are at most m(B−1) such drops since each D_d starts at most m. The first good block starts at some a ≤ Bm(B−1) ≤ m⁵.

Within a good block, replace each comparison by a fixed swap or identity consistent with its observed inputs. Equal bits allow either choice. The resulting circuit has a total permutation π. Run this replacement forever starting at xₐ. For any gate, each input bit comes from a wire on one π-cycle and thus has period at most m in this hypothetical run. The input **pair** has period at most m². Each pair it can ever see already occurred within the good block. Every replacement is therefore valid forever, which proves the lemma.

## The row machine

Let t be a nonincreasing list of lengths below row two with sum R. Allow any finite number of rows and suppress trailing zeros. Put h=max(t), with h=0 for an empty list. For q≥0 define f(q,t) as the unique positive x for which the position

    (x, min(x,q), min(x,q,t₁), min(x,q,t₂), …)

is P. Any longer first row can be cut to any shorter one on this line, proving uniqueness. Each possible cut outside the first row defines one smaller list of nominal lengths independently of x, when legal. It can therefore lead to P for at most one x. There are at most q+R such cuts. At the smallest positive x where none leads to P, all smaller first-row choices are winning for the next player. This proves existence and f(q,t) ≤ q+R+1. The empty tail gives f(q,∅)=q+1 by induction. For three rows, t=(r), this encoding agrees with [Sheiner, Lemma 2.1](https://arxiv.org/pdf/2605.23837v2#page=2).

For q≥h, if f(q,t)≤q then the same first-row target works at every larger q because the clamped position is unchanged. The actual row is then stale. For a three-row tail, f(r,(r))>r when r>0, since x≤r yields a nontrivial full rectangle. Such a rectangle is winning by the usual corner argument. If taking the farthest corner leaves an N-position, its winning reply would itself remove that corner and can be played directly. Thus the first stale step in the three-row case always has equality f(q,t)=q. For general tails the target may already be strictly below h at q=h.

For q≥max(1,h), suppose no strictly shorter first-row target exists. This is decided by the previous value f(q−1,t), since any x<q gives the same clamped position for both q and q−1. Define the sets of nonnegative offsets

    H_q = { f(i,t)−q : 0≤i<q } ∩ {0,1,…},
    V_q = { f(q,u)−q : u obtained by a single cut in t } ∩ {0,1,…}.

A cut at row j of t shortens that row and clamps all later rows to its new length. All such u have smaller sum. Both sets lie in {0,…,R} by the bound above. The smallest nonnegative integer k outside H_q ∪ V_q gives f(q,t)−q. Indeed these sets account for every possible cut below the first row when x≥q, and any first-row shortening below q leads to an N-position. If k=0 the row freezes. Otherwise

    H_{q+1} = dec(H_q ∪ {k}),

where dec deletes zero and subtracts one from every positive entry.

## Turn the row into a comparator network

Assume every lower-mass tail is past onset and their outputs share a period L. Start q at or after this point with q≥max(1,h). In the stale case onset means strictly past the last admissible q. Thus V_q has period L and **never contains 0**. With R≥1 it always contains 1, since deleting the entire tail gives the empty-tail target q+1.

Extend the mechanism even beyond a possible stop by continuing the same update formula when k=0. This extension affects no actual move before a stop. Represent H on m=R+1 bits, numbered 0 to R. The step works as follows.

1. Carry input bit 0.
2. At index j=1,…,R, if j lies in V_q, send bit j directly to output j−1. Otherwise compare bit j to the carry, send the larger to output j−1 and keep the smaller as carry.
3. Send the final carry to output R.

When input 0 is absent, k=0 and the circuit shifts the remaining bits down. When it is present, the first vacant unblocked slot absorbs the carry. If there is none, k=R+1. This proves the circuit implements exactly the extended formula.

Compose L steps. This is a fixed network, so after at most m⁵ whole periods each gate has a fixed wiring. If a stop occurs thereafter, some input bit 0 goes low within a period. Each such bit at a fixed phase repeats with period at most m in whole periods. Any stop must therefore occur during the first m further periods. In particular the row has settled, including the step to move strictly beyond a stop, within

    (m⁵ + m)L

steps of the starting q. A row already frozen before the starting q requires no steps. Otherwise if no stop occurs, the eventual gaps are periodic, since every state and input phase returns after at most the permutation order times L.

Two bits can be removed from this order bound. On a live orbit bit 0 is always 1. Since 1 belongs to V_q, input bit 1 is sent unchanged to the next bit 0. Therefore it too is always 1. Every cycle of π touching either of these two coordinates is constant on the eventual orbit. Ignoring such cycles leaves at most R−1 letters. The least eventual period of the gaps thus divides L times an order on R−1 letters. This also covers stale rows with period 1.

## Combining the rows

For three rows start each r≥1 at T=max(r,max_{j<r} N(j)), with L=Lᵣ₋₁. The preceding argument gives

    N(r) ≤ T + ((r+1)^5 + r+1)L,
    lcm(L,pᵣ)/L divides an order on r−1 letters.

Iterating proves both claimed bounds.

For arbitrary height, consider **all** tails of mass ≤R together. Let J_R denote the lcm of their least eventual periods, assigning period 1 after freezing. For a tail already frozen strictly below q=h, take onset h. Put J₀=1. Cuts in a tail strictly decrease mass, so all tails of mass j can start together, with common forcing period J_{j−1}. Every order on j−1 letters divides lcm(1,…,j−1), with empty lcm 1. Joining the periods at level j therefore costs this factor at most once, however many partitions of j there are. Thus

    J_R divides ∏_{j=1}^R lcm(1,…,j−1),
    maximum onset ≤ R + J_{R−1} ∑_{j=1}^R ((j+1)^5 + j+1)    (R≥1).

Both are exp(O(R²)), since log lcm(1,…,n)=O(n). For an elementary proof, lcm(1,…,2n) divided by lcm(1,…,n) divides binomial(2n,n). Each added prime comes from a power in (n,2n], and its contribution in the factorial valuation of that binomial coefficient is at least one. Iterating over powers of two suffices.

## Scope and replay

The three-row finite-state method and the central-binomial upper bound are from [Nguyen](https://aixiv.online/pdf/2611.00742). [Askgaard, Theorem 1 and pp. 28–30](https://math.colgate.edu/~integers/vg3/vg3.pdf) already used permutation orders for related periodically excluded greedy Nim sequences. The argument here derives the bounds for Chomp directly from the comparator representation, including actual stops, polynomial transient relative to the forcing period, and arbitrary-height tails. It makes no claim of priority for permutation orders themselves. These bounds concern how quickly fixed tails settle. They do not determine a winning opening on all starting rectangles.

Run `python3 -BS check.py` for bounded cross-checks of the row mechanism against direct game play and of the comparator argument against small networks. The check covers all 8,007 nonempty boards fitting in six rows of length at most ten and 74,898 pairs of a two-phase network and a starting bit pattern on one through six wires.
