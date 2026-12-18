# How far to search for a vanishing line in three-row Chomp

If the three-row Chomp board (q,q,r) is a loss for the player to move, then q ≤ floor((5r+4)/3). A finite search therefore decides whether the line of losing positions with bottom row r ever stops.

## The puzzle

A board has row lengths p ≥ q ≥ r. A move removes one square and everything weakly below and to its right. Taking the top left square loses immediately. A board is P if the player to move loses under perfect play, and N otherwise.

Fix r ≥ 1 and let q increase from r. For each q, look for p ≥ q with (p,q,r) a P-position. By the [row lemma](source/README.md) there is one at each q until the first p = q, if any, and none afterwards. Call row r **stale** if this equality ever occurs, and **live** otherwise.

For instance (2,2,1) is P, so row 1 is stale. Once the second row is longer than two, no top-row length gives a P-position.

A search that finds no equality seems unable to rule out a later one. The theorem says when to stop.

## The result

**Theorem.** If (q,q,r) is P with r ≥ 1, then 3q ≤ 5r+4.

So test only r ≤ q ≤ floor((5r+4)/3). If no (q,q,r) in this interval is P, the row is live forever. Every stale row has onset N(r) ≤ floor((5r+4)/3)+1 in Nguyen's convention.

The bound concerns the last admissible column of a stale row. The proof gives no such bound on when a live row’s gaps become periodic.

## Counting positions that share the longest row

Suppose (p,p,r) is P and is the i-th such position by width. The proof counts the P-positions (p,q,t) with the same longest row p and with q < p. There are exactly i of them, their bottom lengths t are distinct, and all are below r. The indices of roughly p/5 earlier stale rows also lie below r and cannot be among those lengths. So r has many distinct values below it, and r is large compared with p.

## Definitions and inputs

Write f(q,r) for the unique positive p such that (p, min(p,q), min(p,q,r)) is P. This convention shortens all rows at a cut in the first row. Put D(q) = f(q,q). Let p₁ < p₂ < … be the widths with a P-position (pᵢ,pᵢ,rᵢ), the winning third-row cut from the full rectangle. Each rᵢ is positive and less than pᵢ, since f(q,0) = q+1 and a full rectangle is N. Different widths have different rᵢ, or a first-row cut would join two P-positions.

We use [Sheiner v2, Lemmas 4.1 and 4.2 and Proposition 4.4](https://arxiv.org/pdf/2605.23837v2#page=6). These give the column maximum D(q), a propagation property, and a partition of the positive integers into the distinct D(q) and the pᵢ. In particular the opening on each rectangle is unique. [Brouwer et al., §8](https://aeb.win.tue.nl/games/chomp.html) covers the classical diagonal and row-start sequences. We also use f(q,r) ≤ q+r+1 from [Appendix A](source/README.md), hence D(q) ≤ 2q+1 for q ≥ 0.

## Proof

### Step 1. Width bounds

Put H(N) = #{i : pᵢ ≤ N}. We show

    ceil((N−1)/3) ≤ H(N) ≤ floor(N/2),     2i ≤ pᵢ ≤ 3i−1.

Since D(q) ≤ 2q+1, at least ceil(N/2) diagonals occur by N, which gives the upper bound on H.

For fixed q, the q+1 entries f(q,r) with 0 ≤ r ≤ q are distinct. An entry p has r < p, since otherwise the clamped board is a full rectangle, so two equal entries would allow a third-row cut between P-positions. By clamping, the entries at most q are exactly the pᵢ ≤ q. The other q+1−H(q) entries fit between q+1 and D(q). Thus D(q) ≥ 2q+1−H(q) ≥ 1+ceil(3q/2). So at most floor(2(N−1)/3)+1 diagonals occur by N. This proves the lower bound on H, that there are infinitely many widths, and the bounds on pᵢ.

### Step 2. Positions sharing the longest row

Fix p = pᵢ and r = rᵢ. We claim there is exactly one P-position (p,q,t) for each q < p with D(q) > p, and no others with q < p.

If D(q) < p, maximality rules it out. Equality is impossible by the partition. If D(q) > p, the board (p,q,q) is N. A first-row cut cannot reach P, since the sole first-row target is longer. A second-row cut to P would make p diagonal. So a third-row cut wins, and it is unique by shortening.

Exactly p−i indices q < p have D(q) ≤ p, since D(q) > q. So there are exactly i such P-positions.

### Step 3. Their bottom lengths

The i bottom lengths t are distinct, or shortening the second row would join two P-positions. All lie in [0,r). For q ≤ r this follows from t < q. For r < q < p, Sheiner's propagation lemma gives some t < r with f(q,t) = p, which is the unique one. In particular all p−1−r columns strictly between r and p supply a position. Hence

    r ≥ i,        p ≤ r+i+1.

### Step 4. An upper bound on the index

For 0 ≤ t < r the board (p,p,t) is N, by a move from (p,p,r). Its winning reply is not a third-row cut, which would give a second P-position on the same line. A first-row cut to P ends at (x,x,t) with x > t, so x is one of the i−1 earlier widths, and each contributes at most one t. A second-row cut to P uses q > t, since otherwise p is diagonal, and Step 2 allows at most i such t. Hence

    rᵢ ≤ 2i−1.

### Step 5. Excluding early indices

Set J = floor((p+1)/5). Then J < i by p ≤ 3i−1. Steps 1, 3 and 4 give, for 1 ≤ j ≤ J,

    rⱼ ≤ 2j−1 < (p−1)/2 ≤ r,
    pⱼ+rⱼ ≤ 5j−2 < p.

Here r ≥ (p−1)/2 follows from r ≥ i and p ≤ r+i+1.

Suppose (p,q,rⱼ) were P with q < p. If q ≥ pⱼ, a first-row cut reaches the P-position (pⱼ,pⱼ,rⱼ), which is impossible. If q < pⱼ, then p = f(q,rⱼ) ≤ q+rⱼ+1 ≤ pⱼ+rⱼ < p, again impossible.

So the J distinct indices rⱼ lie below r and are not among the i bottom lengths of Step 3. Thus

    r ≥ i+floor((p+1)/5) ≥ i+(p−3)/5.

Substituting i ≥ p−r−1 gives 3p ≤ 5r+4. ∎

## How often rows go stale

Let B(R) count the stale rows with 1 ≤ r ≤ R. For every positive R,

    ceil(R/2) ≤ B(R) ≤ floor((5R+3)/7).

By Step 4 the first ceil(R/2) distinct rᵢ all lie in 1,…,R, which gives the lower bound. Using p ≥ 2i in the last display of Step 5 gives 7i ≤ 5r+3, which gives the upper bound. No assumption on the ordering of the stale indices is needed. Both behaviors occur with positive lower density.

The frequency of the widths pᵢ and that of the indices rᵢ are different questions.

## A live-row identity

For a live row r ≥ 1, the sequence f(q,r) for q ≥ 0, **including the clamped terms q < r**, lists every positive integer once except the pᵢ with rᵢ < r.

The clamped terms are D(q) for q < r. Later terms have f(q,r) > q ≥ r. They are distinct by second-row shortening, which also rules out a repeat of an initial diagonal. No omitted width occurs. By Step 3 every occurrence of pᵢ in a smaller column has bottom length below rᵢ. Propagation and Step 2 exclude the remaining cases.

Conversely, take p > r outside the omitted set. Then (p,p,r) is N. A third-row win would put p in the omitted set. A first-row win would be a full rectangle or would make r stale. So a second-row cut puts p in the list, possibly as a clamped term. For p ≤ r the partition into diagonals and third-row openings suffices.

### Mean gap

In the [state update in Appendix A](source/README.md), H_q is the set of all nonnegative offsets f(i,r)−q for 0 ≤ i < q, and k_q = f(q,r)−q. The operation dec discards zero and subtracts one from every remaining element.

The **mean eventual gap** on a live row equals 1+B(r−1), with B(0) = 0. For large q, every positive integer below q except the B(r−1) omissions has appeared among the first q terms, as later terms exceed q. So H_q has size 1+B(r−1). In the periodic regime, summing elements in H_{q+1} = dec(H_q ∪ {k_q}) changes the sum by k_q−|H_q|, since 0 ∈ H_q. Averaging over a period gives the identity.

## Periods and checks

[Appendix A](source/README.md) derives the periodic row update, following [Nguyen](https://aixiv.online/pdf/2611.00742), and bounds the order of the resulting permutations. [Appendix B](source/WIRES.md) uses the lower bound on B to reduce the number of coordinates that can vary on a cycle. Together they bound the joint least eventual period and the largest starting column through row r by

    exp((1/3 + o(1)) r^(3/2) √log r).

In `source/`, run `python3 -BS stale.py` for direct-play comparisons and checks of live orbits. Run `python3 -BS check.py` for the comparator calculation. The finite tests check the constructions. The counting and period arguments cover arbitrarily long rows.
