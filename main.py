#!/usr/bin/env python3
"""make.fun 0/1 Knapsack Blitz: exact meet-in-the-middle, capacity/value DP, and Pareto-frontier dispatch."""

import os
from bisect import bisect_right


def _mitm(items, W):
    half = len(items) // 2
    halves = (items[:half], items[half:])
    subset_lists = []
    for half_items in halves:
        subsets = [(0, 0)]
        for w, v in half_items:
            subsets += [(pw + w, pv + v) for pw, pv in subsets if pw + w <= W]
        subset_lists.append(subsets)

    a_subsets, b_subsets = subset_lists
    b_subsets.sort()
    b_weights = []
    b_prefix = []
    best = -1
    for w, v in b_subsets:
        if v > best:
            b_weights.append(w)
            b_prefix.append(v)
            best = v

    answer = 0
    for w, v in a_subsets:
        i = bisect_right(b_weights, W - w) - 1
        if i >= 0:
            candidate = v + b_prefix[i]
            if candidate > answer:
                answer = candidate
    return answer


def _frontier(items, W):
    st = [(0, 0)]
    for w, v in items:
        new = [(sw + w, sv + v) for sw, sv in st if sw + w <= W]
        if not new:
            continue

        la = len(st)
        ln = len(new)
        merged = []
        i = 0
        j = 0
        best = -1
        while i < la or j < ln:
            if j >= len(new) or (i < len(st) and st[i][0] <= new[j][0]):
                state = st[i]
                i += 1
            else:
                state = new[j]
                j += 1
            if state[1] > best:
                merged.append(state)
                best = state[1]
        st = merged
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
    INF = 1 << 62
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
    by_weight = {}
    for w, v in usable:
        by_weight.setdefault(w, []).append(v)

    pairs = []
    for w, values in by_weight.items():
        limit = W // w
        if len(values) > limit:
            values.sort(reverse=True)
            values = values[:limit]
        pairs.extend((w, v) for v in values)
    return pairs


def _truncate_val(usable, totV):
    by_value = {}
    for w, v in usable:
        by_value.setdefault(v, []).append(w)

    pairs = []
    for v, weights in by_value.items():
        limit = totV // v
        if len(weights) > limit:
            weights.sort()
            weights = weights[:limit]
        pairs.extend((w, v) for w in weights)
    return pairs


def solve(text):
    nums = list(map(int, text.split()))
    T = nums[0]
    pos = 1
    out = []
    ap = out.append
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
        totw = sum(w for w, _ in usable)
        if totw <= W:
            ap(str(sum(v for _, v in usable)))
            continue
        if n <= 30:
            ap(str(_mitm(usable, W)))
            continue
        totV = sum(v for _, v in usable)
        if n * W <= n * totV:
            ap(str(_cap_dp(_truncate_cap(usable, W), W)))
        elif n * totV <= 100000:
            ap(str(_val_dp(_truncate_val(usable, totV), totV, W)))
        else:
            ap(str(_frontier(_truncate_val(usable, totV), W)))
    return '\n'.join(out) + '\n'


def main():
    for name in os.listdir('/input'):
        if name.endswith('.in'):
            break
    with open('/input/' + name, 'rb') as f:
        text = f.read().decode()
    result = solve(text)
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write(result)


main()
