import sys
from math import gcd

def bitset_yes(vals, target, lo, hi):
    bits = 1 << (-lo)
    for v in vals:
        if v > 0:
            bits |= bits << v
        elif v < 0:
            bits |= bits >> (-v)
    return (bits >> (target - lo)) & 1 == 1

def mitm_yes(vals, target):
    n = len(vals)
    half = n // 2
    a, b = vals[:half], vals[half:]
    # NumPy path when values safely fit int64 subset sums.
    if sum(abs(v) for v in vals) < 4_000_000_000_000_000_000:
        try:
            import numpy as np
            def sums(part):
                arr = np.zeros(1, dtype=np.int64)
                for v in part:
                    arr = np.concatenate([arr, arr + np.int64(v)])
                return arr
            sa = sums(a)
            sb = np.unique(sums(b))
            need = np.int64(target) - sa
            idx = np.searchsorted(sb, need)
            idx_c = np.minimum(idx, sb.size - 1)
            return bool(np.any(sb[idx_c] == need))
        except ImportError:
            pass
    def sums_set(part):
        s = {0}
        for v in part:
            s |= {x + v for x in s}
        return s
    sa = sums_set(a)
    sb = sums_set(b)
    if len(sa) > len(sb):
        sa, sb = sb, sa
    return any(target - x in sb for x in sa)

def branch_yes(vals, target):
    vals = sorted(vals, key=abs, reverse=True)
    n = len(vals)
    suf_pos = [0] * (n + 1)
    suf_neg = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suf_pos[i] = suf_pos[i + 1] + (vals[i] if vals[i] > 0 else 0)
        suf_neg[i] = suf_neg[i + 1] + (vals[i] if vals[i] < 0 else 0)
    seen = set()
    stack = [(0, target)]
    while stack:
        i, rem = stack.pop()
        if rem == 0:
            return True
        if i == n or rem > suf_pos[i] or rem < suf_neg[i]:
            continue
        key = (i, rem)
        if key in seen:
            continue
        seen.add(key)
        stack.append((i + 1, rem))
        stack.append((i + 1, rem - vals[i]))
    return False

def solve_one(vals, target):
    if target == 0:
        return True
    vals = [v for v in vals if v]
    if not vals:
        return False
    lo = sum(v for v in vals if v < 0)
    hi = sum(v for v in vals if v > 0)
    if target < lo or target > hi:
        return False
    g = 0
    for v in vals:
        g = gcd(g, v)
    if g > 1:
        if target % g:
            return False
        vals = [v // g for v in vals]
        target //= g
        lo //= g; hi //= g
    if all(v > 0 for v in vals):
        vals = [v for v in vals if v <= target]
        hi = sum(vals); lo = 0
        if target > hi:
            return False
    width = hi - lo
    n = len(vals)
    # Python big-int bitset: C-speed shifts, best for moderate ranges.
    if width <= 8_000_000 or n * width <= 400_000_000:
        return bitset_yes(vals, target, lo, hi)
    if n <= 44:
        return mitm_yes(vals, target)
    return branch_yes(vals, target)

def main():
    data = sys.stdin.buffer.read()
    if not data.strip():
        return
    nums = list(map(int, data.split()))
    count = nums[0]
    pos = 1
    out = []
    for _ in range(count):
        if pos + 1 >= len(nums):
            break
        n, target = nums[pos], nums[pos + 1]
        pos += 2
        vals = nums[pos:pos + n]
        pos += n
        out.append("YES" if solve_one(vals, target) else "NO")
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))

if __name__ == "__main__":
    main()
