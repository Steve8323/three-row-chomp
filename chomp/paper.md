# When losing positions disappear in three-row Chomp

**Abstract.** In a three-row game, how far must we search before concluding that a line of losing positions will continue forever? The last possible point of termination grows at most linearly with the shortest row. We also bound how many lines can terminate. The proof counts different losing positions that have the same longest row.

## The game

A board has row lengths p ≥ q ≥ r. A move removes one square and everything weakly below and to its right. Taking the top left square loses immediately. Call a board P if the player to move loses under perfect play, and N otherwise. For instance (2,2,1) is P. With the bottom length fixed at one, extending the second row past two never again permits a P-position, however long the first row is.

Fix the bottom-row length r≥1. Read P as a loss for the next player. As the middle-row length q increases from r, look for a top-row length p ≥ q with (p,q,r) a P-position. By the [row lemma](source/README.md) there is one at each q until the first p=q, if any. After this equality there are none. Call the row **stale** if this equality ever occurs, and **live** otherwise.

**Finite decision rule.** Test only

    r ≤ q ≤ floor((5r+4)/3).

If no (q,q,r) is P in this interval the row is live forever. In particular, every stale row has onset N(r) ≤ floor((5r+4)/3)+1 in Nguyen's convention. This is a bound on the last admissible column of a stale row. It does not bound the start of periodicity for a live row by the same formula.

**Frequency.** If B(R) counts the stale rows with 1 ≤ r ≤ R, then

    ceil(R/2) ≤ B(R) ≤ floor((5R+3)/7).

In particular both behaviors occur with positive lower density. These inequalities are for every positive R. No assumption on the ordering of the stale row indices is required.

## Preliminaries and prior work

Write f(q,r) for the unique positive p such that (p,min(p,q),min(p,q,r)) is P. This convention shortens all rows at a cut in the first row. Put D(q)=f(q,q), and write p₁ < p₂ < … for the widths admitting P-positions of the form (pᵢ,pᵢ,rᵢ). Such a position describes the winning third-row cut from the full rectangle. Each rᵢ is positive and less than pᵢ since f(q,0)=q+1 and a full rectangle is N. Two different widths cannot have the same rᵢ, since a first-row cut would join P-positions.

We use [Sheiner v2, Lemmas 4.1 and 4.2 and Proposition 4.4](https://arxiv.org/pdf/2605.23837v2#page=6). These give the column maximum D(q), the propagation property used below, and a partition of positive integers into the distinct D(q) and the pᵢ. In particular the opening on each rectangle is unique. See also [Brouwer et al., §8](https://aeb.win.tue.nl/games/chomp.html) for the classical diagonal and row-start sequences. The frequency of the **widths** pᵢ and that of the **indices** rᵢ are different questions.

Here is the width estimate we need. Put H(N)=#{i : pᵢ ≤ N}. Then

    ceil((N−1)/3) ≤ H(N) ≤ floor(N/2),     2i ≤ pᵢ ≤ 3i−1.

The upper bound on H follows from D(q)≤2q+1 for q≥0, so at least ceil(N/2) diagonals occur by N. For each fixed q all q+1 entries f(q,r), 0≤r≤q, are distinct. An entry p always has r<p since otherwise the clamped board is a full rectangle. Two equal entries would therefore allow a third-row cut between P-positions. The entries at most q are exactly the pᵢ≤q by clamping. The remaining q+1−H(q) entries must fit between q+1 and D(q). Thus D(q)≥2q+1−H(q)≥1+ceil(3q/2). At most floor(2(N−1)/3)+1 diagonals occur by N, proving the lower bound on H, infinitude, and the bounds on pᵢ.

## Counting the smaller P-positions

Fix p=pᵢ and r=rᵢ. There are exactly i P-positions (p,q,t) with q<p. In fact there is exactly one for each q<p with D(q)>p. If D(q)<p, maximality rules it out. Equality is impossible. When D(q)>p, the board (p,q,q) is N and cannot reach P by a first-row cut, since its sole first-row target is longer. A second-row cut would make p diagonal. Thus there is a winning third-row cut, unique by shortening. Exactly p−i indices q<p have D(q)≤p since D(q)>q. This proves the count.

All i bottom lengths t are distinct, or shortening the second row would join P-positions. They all lie in [0,r). For q≤r this follows from t<q. For r<q<p, Sheiner's propagation lemma gives some t<r with f(q,t)=p, hence the unique one. In particular all p−1−r columns strictly between r and p supply a position. We have proved

    r ≥ i,        p ≤ r+i+1.

## Upper bound on r

For every 0≤t<r the board (p,p,t) is N by a move from (p,p,r). Its winning reply cannot be a third-row cut, since that would give a second P-position on this same line. A first-row cut to P must end at (x,x,t) for x>t, so x is one of the i−1 earlier widths. Each contributes at most one t. A second-row cut to P must use q>t since otherwise p is diagonal. There are at most i such t by the count above. Hence

    rᵢ ≤ 2i−1.

The first ceil(R/2) distinct rᵢ all lie in 1,…,R, proving the lower bound on B(R).

## Excluding early rows and obtaining the cutoff

We can count additional indices below r which cannot be among the i bottom lengths. Set J=floor((p+1)/5). Then J<i by p≤3i−1. For 1≤j≤J,

    rⱼ ≤ 2j−1 < (p−1)/2 ≤ r,
    pⱼ+rⱼ ≤ 5j−2 < p.

Here r≥(p−1)/2 follows from r≥i and p≤r+i+1. If (p,q,rⱼ) were P with q<p, then q≥pⱼ would allow a first-row cut to (pⱼ,pⱼ,rⱼ), impossible. But q<pⱼ implies p=f(q,rⱼ)≤q+rⱼ+1≤pⱼ+rⱼ<p, again impossible. These J different indices are therefore additional to the i counted lengths. Thus

    r ≥ i+floor((p+1)/5) ≥ i+(p−3)/5.

Using i≥p−r−1 gives 3p≤5r+4, the claimed cutoff. Alternatively p≥2i gives 7i≤5r+3, proving the upper bound on B(R).

## A live-row identity

There is a useful exact check on the periodic part. For a live row r≥1, the sequence f(q,r) for q≥0, **including the clamped terms q<r**, lists every positive integer once except the pᵢ with rᵢ<r.

The initial clamped terms are D(q), q<r. Later terms have f(q,r)>q≥r. They are distinct by second-row shortening, which also rules out a repeat of an initial diagonal. No omitted width pᵢ can occur, by propagation and the count above. Conversely for p>r outside the omitted set, (p,p,r) is N. A third-row win would put p in the omitted set and a first-row win would be a full rectangle or would make r stale. Thus a second-row cut gives p in the list, including a possible clamped term. For p≤r the partition into diagonals and third-row openings suffices.

For the [state update in Appendix A](source/README.md), H_q is the set of all nonnegative offsets f(i,r)−q for 0≤i<q. Write k_q=f(q,r)−q. The operation dec discards zero and subtracts one from every remaining element.

Consequently the **mean eventual gap** on a live row equals 1+B(r−1), with B(0)=0. Indeed for large q every integer below q except the B(r−1) omissions has appeared among the first q terms, as later terms exceed q. The state H_q therefore has size 1+B(r−1). In the periodic regime, summing its elements in the update H_{q+1}=dec(H_q ∪ {k_q}) shows that the change is k_q−|H_q|, since 0∈H_q. Average over a period to obtain the identity.

## Periods and replay

A bound on the last column of a terminating row leaves a separate question for rows that never terminate. [Appendix A](source/README.md) derives the periodic row update, following [Nguyen](https://aixiv.online/pdf/2611.00742), and bounds the order of the resulting permutations. [Appendix B](source/WIRES.md) uses the lower bound on B to reduce the number of coordinates that can vary on a cycle. Together they bound the joint least eventual period and the largest starting column through row r by

    exp((1/3 + o(1)) r^(3/2) √log r).

In `source/`, run `python3 -BS stale.py` for direct-play comparisons and checks of live orbits. Run `python3 -BS check.py` for the comparator calculation. The finite tests check the constructions. The counting and period arguments cover arbitrarily long rows.
