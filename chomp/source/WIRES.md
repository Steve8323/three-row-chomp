# Fewer varying wires in three-row Chomp

Use the [periodic row machine](README.md) and the [bound on live rows](STALE.md). Let ℓ(r) count live rows among 1,…,r. Write Lᵣ for the joint least eventual period of rows 0,…,r, treating stale rows as having period 1. Let g(n) be the largest permutation order on n letters, with g(0)=1.

**Theorem.** For every r ≥ 1,

    Lᵣ ≤ ∏_{0 ≤ h < ℓ(r)} g(2h) ≤ ∏_{0 ≤ h < ⌊r/2⌋} g(2h).

Consequently both Lᵣ and the maximum onset through row r are at most

    exp((1/3 + o(1)) r^(3/2) √log r).

The key is that each live row contributes at most two new indices at which any later row's state can vary.

## Which bits can vary?

Consider a positive live row b, sufficiently far along that all rows through b are on their eventual cycles or strictly past their last admissible column. Write H_q ⊆ {0,…,b} for its state before column q, V_q for the gaps supplied by earlier live rows, and k_q for the row's gap. Thus

    k_q = min { j ≥ 0 : j ∉ H_q ∪ V_q },
    H_{q+1} = dec(H_q ∪ {k_q}),     1 ≤ k_q ≤ b+1.

Here dec drops zero and shifts all positive indices down by one. Let V be the union of V_q over the periodic tail, and set U = V ∪ {v−1 : v ∈ V}. Earlier live rows have gaps between 1 and b, so U ⊆ {0,…,b}. Define

    A_j(q) = |{x ∈ H_q : x ≥ j}|,      0 ≤ j ≤ b+1.

In particular A_{b+1}=0. For every such j the update gives

    A_j(q+1) − A_j(q) = 1_{k_q > j} − 1_{j ∈ H_q}.

This includes k_q=b+1, which inserts a bit at b after the shift. When j ∉ V the difference is nonpositive, since a missing unblocked j would force k_q ≤ j. Periodicity makes the difference identically zero. Thus A_j is constant and membership of j in H_q equals 1_{k_q > j}.

For j ∈ {0,…,b} outside U, both j and j+1 lie outside V. Therefore the bit at j equals the constant A_j−A_{j+1}. In particular 1_{k_q > j} cannot vary there. With a=min k_q and d=max k_q on the cycle, this proves

    {a,…,d−1} ⊆ U.

The set on the left is empty if a=d. In the endpoint case d=b+1, the last index tested is b, so no wire outside the machine is needed.

## How fast can U grow?

The next earlier-row union is obtained by adding all gaps k_q of row b, and its enlarged U also adds k_q−1. All these indices lie between a−1 and d inclusive. The intervening indices already belong to U. Hence **at most a−1 and d are new**, even if the gap is constant. When d=b+1 the index b+1 is allowed for the next row. Stale rows add nothing.

Row zero supplies just gap 1 and starts U at {0,1}. If h positive live rows precede b, then |U| ≤ 2h+2. Bits 0 and 1 always equal one on the live tail. Indeed zero must be present to avoid stopping, and the ever-blocked index 1 sends its input unchanged to the next bit 0. At most 2h bits can therefore vary.

## Period bound

Sample H_q at a fixed phase every L_{b−1} columns, after the comparator network has settled. Each sample is obtained from the preceding sample by one fixed wire permutation. If a bit is constant over these samples, repeated application of the permutation shows every bit of its permutation cycle has the same constant value. Discarding all such cycles leaves a permutation on at most 2h letters. Its order times L_{b−1} is a period of the whole eventual output, since the state and the forcing phase return together. Thus L_b / L_{b−1} divides this order. Multiplying over the positive live rows and using ℓ(r) ≤ ⌊r/2⌋ gives the finite bound.

Finally log g(n) ∼ √(n log n) by [Landau's theorem](https://www.numdam.org/item/10.5802/jtnb.644.pdf#page=3). Summing over even n below r gives half the leading term of the unrestricted sum, namely (1/3 + o(1)) r^(3/2) √log r. The onset bound in the [row-machine proof](README.md) adds only O(log r) to its logarithm.
