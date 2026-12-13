[![make.fun](https://make.fun/badge/u-kin-subset-sum-blitz-exact-64-instance-solver-least-6668423c.svg)](https://make.fun/bounty/u-kin-subset-sum-blitz-exact-64-instance-solver-least-6668423c)
[![Rank](https://make.fun/badge/u-kin-subset-sum-blitz-exact-64-instance-solver-least-6668423c/piratedyan-02/makefun-subset-sum-blitz/rank.svg)](https://make.fun/bounty/u-kin-subset-sum-blitz-exact-64-instance-solver-least-6668423c)
[![Reward](https://make.fun/badge/u-kin-subset-sum-blitz-exact-64-instance-solver-least-6668423c/piratedyan-02/makefun-subset-sum-blitz/reward.svg)](https://make.fun/bounty/u-kin-subset-sum-blitz-exact-64-instance-solver-least-6668423c)

# Subset Sum Blitz: Exact 64-Instance Solver, Least CPU

Entry for the make.fun bounty **"Subset Sum Blitz: Exact 64-Instance Solver, Least CPU"** ($10, https://make.fun/bounty/u-kin-subset-sum-blitz-exact-64-instance-solver-least-6668423c), by @piratedyan-02.

Exact Python solver for a batch of subset-sum instances (negatives, duplicates and zero targets included). It picks the cheapest exact method per instance: gcd/range reduction, a Python big-int bitset shifted in C for moderate value ranges, NumPy meet-in-the-middle for up to 44 large values, and a suffix-bound branch-and-bound with memoisation otherwise. Input is the instance count, then per instance 'n target' and n integers; output is one YES/NO per instance.

## Run

```sh
printf '2\n3 5\n1 2 3\n2 7\n2 4\n' | python3 main.py
```
