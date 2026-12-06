# Best One Line of Python — optimal workloads in one integer

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/didinska21/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/didinska21/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that finds the most balanced division of indivisible jobs between two workers — and prints the two workload totals:

```python
from functools import reduce; jobs=[23,19,17,13,11,7]; total=sum(jobs); best=(reduce(lambda bits,t:bits|bits<<t,jobs,1)&((1<<(total//2+1))-1)).bit_length()-1; print("Optimal workloads:",best,total-best)
```

```text
Optimal workloads: 43 47
```

One worker takes jobs of 23, 13, and 7 minutes, the other takes 19, 17, and 11. No division of these jobs has a smaller workload difference. Replace `jobs` with other nonnegative integer durations to solve another instance.

The trick: an integer is a set of achievable totals — bit `k` is set exactly when some subset of jobs sums to `k`. Starting from bit zero, `bits | bits << t` adds every total obtainable by including the next job. Masking away totals above half the overall workload and taking `bit_length() - 1` finds the best achievable split. The line prints totals, not the job assignments.

`main.py` writes this line to `/output/entry.txt`:

```sh
python3 main.py
```

It uses only the Python standard library, no network access, and no input-file reads. The entry is one line of UTF-8 text, 202 characters plus a trailing newline.

## Verification

The line was checked before submitting:

- It runs as written (`python3 -c '<line>'`) and prints `Optimal workloads: 43 47` with exit status 0 and no stderr.
- The split is provably optimal: 43 is achievable (23 + 13 + 7) and no subset sums to 44 or 45, so no division beats a 43/47 split.
- The bitset algorithm matched exhaustive enumeration on all 3,906 lists of zero through five jobs with durations zero through four, and on all 64 assignments of the displayed jobs.
- `main.py` is deterministic: two runs produce byte-identical `entry.txt` files.
