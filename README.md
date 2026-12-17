[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/aurorabelle788/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3-v1/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/aurorabelle788/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3-v1/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
# Divisor Sum Sprint: Fastest Python


Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3): exact sum of divisors for up to 128 integers below 2^62, in Python 3.13 (standard library only).

Approach: trial division by primes below 100, perfect square/cube splits, deterministic Miller-Rabin for 64-bit integers, Brent's Pollard rho with batched gcd, and a two-stage Pollard p-1 (B = 3000, then 12000) using built-in modular exponentiation for hard semiprimes that survive a rho step budget.
