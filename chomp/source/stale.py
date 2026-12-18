"""Cross-check the stale-row bounds, live means and varying wires. No external packages."""
from functools import lru_cache
from itertools import combinations_with_replacement

@lru_cache(None)
def cold(p, q, r):
    # Raw game. A first-row cut to zero is suicidal.
    if any(cold(x, min(x, q), min(x, r)) for x in range(1, p)):
        return False
    if any(cold(p, x, min(x, r)) for x in range(q)):
        return False
    return not any(cold(p, q, x) for x in range(r))

def columns(n):
    # Full columns from the clamped mex recurrence, with no bound on staleness.
    d, seen, cols, starts = [], [], [], []
    for q in range(n+1):
        seen.append(set(d))
        used, col = set(), []
        for r in range(q+1):
            if r < q and cols[-1][r] < q:
                p = cols[-1][r]
            else:
                p = max(1, q)
                while p in seen[r] or p in used:
                    p += 1
                if p == q:
                    starts.append((q,r))
                seen[r].add(p)
            assert r < p <= q+r+1 and p not in used
            col.append(p)
            used.add(p)
        assert p == max(col) and p > q
        d.append(p)
        cols.append(col)
    return d, cols, starts

def check(n=512, limit=240, depth=52):
    d, cols, starts = columns(n)
    def f(q,r):
        return cols[q][min(q,r)]
    count = 0
    for r,q,p in combinations_with_replacement(range(depth+1),3):
        if p:
            assert cold(p,q,r) == (f(q,r)==p)
            count += 1
    print('three-row boards vs direct play',count)
    stale = dict((r,p) for p,r in starts)
    assert len(stale) == len(starts)
    assert set(range(1,n+1)) == ({p for p in d if p<=n} ^ set(stale.values()))
    for i,(p,r) in enumerate(starts,1):
        assert 2*i<=p<=3*i-1 and i+(p+1)//5<=r<=2*i-1
        assert 3*p<=5*r+4
        hits = [(q,cols[q].index(p)) for q in range(p) if p in cols[q]]
        bottom = {t for q,t in hits}
        assert len(hits)==len(bottom)==i and max(bottom)<r
        assert all(t not in bottom and t<r for _,t in starts[:(p+1)//5])
        assert {q for q,t in hits} == {q for q in range(p) if d[q]>p}
    print('stale starts checked by width through',n,'count',len(starts))

    # At Q the complete state vector for all live rows repeats after two
    # columns. This certifies the periodic continuation by induction.
    Q=n-2
    assert (5*limit+4)//3<Q
    V, U, live, varying = {1}, {0,1}, 0, []
    for r in range(1,limit+1):
        B=sum(x<=r for x in stale)
        assert (r+1)//2<=B<=(5*r+3)//7
        if r in stale:
            assert f(Q,r)==stale[r]<Q
            continue
        seq = [f(q,r) for q in range(n+1)]
        assert min(seq[q]-q for q in range(r,n+1))>0
        assert len(set(seq))==len(seq)
        assert set(range(1,Q))-set(seq) == {p for p,t in starts if t<r}
        H = [{p-q for p in seq[:q] if p>=q} for q in (Q,Q+1,Q+2)]
        assert H[0]==H[2]
        k = [seq[q]-q for q in (Q,Q+1)]
        assert sum(k)==2*(1+B)==2*len(H[0])
        assert set(range(min(k),max(k)))<=U
        assert H[0]^H[1] <= U-{0,1}
        if k[0]!=k[1]:
            varying.append(r)
        live+=1
        V.update(k)
        U = V | {j-1 for j in V}
        assert len(U)<=2*live+2
    assert varying[0]==120
    print('joint two-column cycle through',limit,'live',live,'stale',limit-live,
          'period-two rows',varying)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    check()
