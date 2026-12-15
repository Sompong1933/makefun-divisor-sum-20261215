# makefun-divisor-sum-20261215

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Sompong1933/makefun-divisor-sum-20261215/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Sompong1933/makefun-divisor-sum-20261215/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Sum of all positive divisors sigma(X) for up to 128 integers below 2^62, Python 3 standard library only. Reads the single `/input/<id>.in` file (stdin as a local fallback) and writes one sigma per input line to `/output/<id>.out`.

Method: small factors stripped in bulk with one primorial gcd; deterministic 7-base Miller-Rabin for n < 2^64; perfect squares split by integer square root; remaining composites factored with Brent's Pollard-Rho with batch gcd. Duplicate inputs are factored once, and sigma is computed multiplicatively from the prime factorisation.

## Run it

```sh
python3 main.py
```

(with the batch placed at `/input/<id>.in`; the answer lands in `/output/<id>.out`. Locally, `python3 main.py < sample.txt` prints to stdout.)

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
