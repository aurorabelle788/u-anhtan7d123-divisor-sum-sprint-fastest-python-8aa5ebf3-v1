import os
from math import gcd, isqrt

_s = bytearray(b"\x01") * 100
_s[0:2] = b"\x00\x00"
for _i in range(2, 10):
    if _s[_i]:
        _s[_i * _i :: _i] = b"\x00" * len(_s[_i * _i :: _i])
PRIMES = [i for i in range(100) if _s[i]]
EXPS = None  # Pollard p-1 stage exponents, built lazily


def is_prime(n):
    # n has no prime factor below 100 (caller trial-divided those out)
    if n < 10000:
        return True
    d = n - 1
    r = (d & -d).bit_length() - 1
    d >>= r
    if n < 25326001:
        bases = (2, 3, 5)
    elif n < 3215031751:
        bases = (2, 3, 5, 7)
    elif n < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    elif n < 3474749660383:
        bases = (2, 3, 5, 7, 11, 13)
    elif n < 341550071728321:
        bases = (2, 3, 5, 7, 11, 13, 17)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n, budget, state=None):
    """Brent's Pollard rho. Returns a proper factor, or None with a resume
    state if the step budget runs out first."""
    if state is None:
        c, y, r, q = 1 + n % 1000003, 2 + n % 999983, 1, 1
    else:
        c, y, r, q = state
    steps = 0
    while True:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        steps += r
        k = 0
        while k < r:
            ys = y
            m = r - k
            if m > 256:
                m = 256
            mm = m
            while mm >= 8:
                qq = 1
                for _ in range(8):
                    y = (y * y + c) % n
                    qq *= x - y
                q = q * qq % n
                mm -= 8
            while mm:
                y = (y * y + c) % n
                q = q * (x - y) % n
                mm -= 1
            steps += m
            k += m
            g = gcd(q, n)
            if g > 1:
                if g == n:
                    g = 1
                    while g == 1:
                        ys = (ys * ys + c) % n
                        g = gcd(x - ys, n)
                    if g == n:  # cycle closed without a factor: new polynomial
                        c += 1
                        y, r, q = ys + 2, 1, 1
                        break
                return g, None
            if steps >= budget:
                return None, (c, y, r * 2, q)
        else:
            r *= 2


def p_minus_1(n):
    global EXPS
    if EXPS is None:
        s = bytearray(b"\x01") * 12001
        s[0:2] = b"\x00\x00"
        for i in range(2, 110):
            if s[i]:
                s[i * i :: i] = b"\x00" * len(s[i * i :: i])
        e1 = e2 = 1
        for p in range(2, 12001):
            if s[p]:
                q = p
                while q * p <= 3000:
                    q *= p
                if p <= 3000:
                    e1 *= q
                while q * p <= 12000:
                    q *= p
                e2 *= q
        EXPS = (e1, e2 // e1)
    a = 2
    for e in EXPS:
        a = pow(a, e, n)
        g = gcd(a - 1, n)
        if 1 < g < n:
            return g
        if g == n:
            g = gcd(pow(2, e // 2, n) - 1, n)
            return g if 1 < g < n else None
    return None


def sigma(n):
    ans = 1
    m = n
    for p in PRIMES:
        if m % p == 0:
            s = t = 1
            while m % p == 0:
                m //= p
                t *= p
                s += t
            ans *= s
            if m == 1:
                return ans
    stack = [m]
    factors = []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        r = isqrt(m)
        if r * r == m:
            stack.append(r)
            stack.append(r)
            continue
        if m > 1000000000:
            t = round(m ** (1 / 3))
            for u in (t - 1, t, t + 1):
                if u * u * u == m:
                    stack.extend((u, u, u))
                    break
            else:
                t = 0
            if t:
                continue
        if is_prime(m):
            factors.append(m)
            continue
        d, state = rho(m, 12000)
        if d is None:
            d = p_minus_1(m)
            if d is None:
                d, _ = rho(m, 1 << 62, state)
        stack.append(d)
        stack.append(m // d)
    factors.sort()
    i = 0
    while i < len(factors):
        p = factors[i]
        s = t = 1
        while i < len(factors) and factors[i] == p:
            i += 1
            t *= p
            s += t
        ans *= s
    return ans


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    cache = {}
    out = []
    for x in data[1:]:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        out.append(str(v))
    with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


main()
