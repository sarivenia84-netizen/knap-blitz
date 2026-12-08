#!/usr/bin/env python3
"""0/1 Knapsack Blitz — exact solver, dispatch per case:
all-fit -> sum; n<=30 -> meet in the middle;
n*W <= n*totV -> capacity DP (top W//w values per weight class);
tiny value dim -> value DP; else Pareto state frontier over value-truncated items.
"""
import os
from bisect import bisect_right

INF = 1 << 62


def _mitm(items, W):
    n = len(items)
    A = items[:n // 2]
    B = items[n // 2:]

    def gen(lst):
        res = [(0, 0)]
        for w, v in lst:
            res += [(pw + w, pv + v) for pw, pv in res if pw + w <= W]
        return res

    ga = gen(A)
    gb = gen(B)
    gb.sort()
    ws = []
    pref = []
    best = -1
    for w, v in gb:
        if v > best:
            best = v
        ws.append(w)
        pref.append(best)
    ans = 0
    for w, v in ga:
        i = bisect_right(ws, W - w) - 1
        if i >= 0:
            t = v + pref[i]
            if t > ans:
                ans = t
    return ans


def _frontier(items, W):
    st = [(0, 0)]
    for w, v in items:
        new = [(sw + w, sv + v) for sw, sv in st if sw + w <= W]
        if not new:
            continue
        out = []
        i = j = 0
        la, ln = len(st), len(new)
        bestv = -1
        while i < la or j < ln:
            if j >= ln or (i < la and st[i][0] <= new[j][0]):
                cw, cv = st[i]
                i += 1
            else:
                cw, cv = new[j]
                j += 1
            if cv > bestv:
                bestv = cv
                out.append((cw, cv))
        st = out
    return st[-1][1]


def _cap_dp(pairs, W):
    pairs.sort()
    dp = [0] * (W + 1)
    cum = 0
    for w, v in pairs:
        cum += w
        if cum > W:
            cum = W
        hi = cum + 1
        if hi > w:
            seg = dp[w:hi]
            dp[w:hi] = [x if x >= y + v else y + v for x, y in zip(seg, dp)]
    return max(dp)


def _val_dp(pairs, totV, W):
    pairs.sort(key=lambda t: t[1])
    dp = [0] + [INF] * totV
    cum = 0
    for w, v in pairs:
        cum += v
        if cum > totV:
            cum = totV
        hi = cum + 1
        if hi > v:
            seg = dp[v:hi]
            dp[v:hi] = [x if x <= y + w else y + w for x, y in zip(seg, dp)]
    for u in range(totV, -1, -1):
        if dp[u] <= W:
            return u
    return 0


def _truncate_cap(usable, W):
    byw = {}
    for w, v in usable:
        lw = byw.get(w)
        if lw is None:
            byw[w] = [v]
        else:
            lw.append(v)
    pairs = []
    for w, vals in byw.items():
        k = W // w
        if len(vals) > k:
            vals.sort(reverse=True)
            del vals[k:]
        pairs.extend((w, v) for v in vals)
    return pairs


def _truncate_val(usable, totV):
    byv = {}
    for w, v in usable:
        lv = byv.get(v)
        if lv is None:
            byv[v] = [w]
        else:
            lv.append(w)
    pairs = []
    for v, ws in byv.items():
        k = totV // v
        if len(ws) > k:
            ws.sort()
            del ws[k:]
        pairs.extend((w, v) for w in ws)
    return pairs


def solve(text):
    nums = list(map(int, text.split()))
    out = []
    ap = out.append
    T = nums[0]
    pos = 1
    for _ in range(T):
        N = nums[pos]
        W = nums[pos + 1]
        p0 = pos + 2
        ws = nums[p0:p0 + 2 * N:2]
        vs = nums[p0 + 1:p0 + 2 * N:2]
        pos = p0 + 2 * N
        usable = [(w, v) for w, v in zip(ws, vs) if w <= W and v > 0]
        if not usable:
            ap('0')
            continue
        n = len(usable)
        totw = 0
        for w, _ in usable:
            totw += w
        if totw <= W:
            s = 0
            for _, v in usable:
                s += v
            ap(str(s))
            continue
        if n <= 30:
            ap(str(_mitm(usable, W)))
            continue
        totV = 0
        for _, v in usable:
            totV += v
        if n * W <= n * totV:
            ap(str(_cap_dp(_truncate_cap(usable, W), W)))
        elif n * totV <= 100000:
            ap(str(_val_dp(_truncate_val(usable, totV), totV, W)))
        else:
            ap(str(_frontier(_truncate_val(usable, totV), W)))
    return '\n'.join(out) + '\n'


def main():
    src = None
    for name in os.listdir('/input'):
        if name.endswith('.in'):
            src = name
            break
    text = open('/input/' + src, 'rb').read().decode()
    result = solve(text)
    dst = '/output/' + src[:-3] + '.out'
    with open(dst, 'w') as f:
        f.write(result)


main()
