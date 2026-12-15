#!/usr/bin/env python3
"""Sum of positive divisors sigma(X) for up to 128 integers X < 2^62.

Reads /input/<id>.in (stdin as a local fallback), writes one sigma per
line to /output/<id>.out (stdout as a local fallback).

Factorisation: small factors stripped in bulk with one primorial gcd,
deterministic 7-base Miller-Rabin for n < 2^64, perfect squares split
by integer square root, and Brent's Pollard-Rho with batch gcd for the
remaining composites. Duplicate inputs are factored once; sigma is
multiplicative over the prime factorisation.
"""
import math
import os
import sys

# Primes up to 1000 and their product, for bulk small-factor stripping.
_sieve = bytearray(b"\x01") * 1001
_sieve[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
SMALL = [i for i in range(1001) if _sieve[i]]
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p

# Deterministic Miller-Rabin bases for n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        if a >= n:
            a %= n
            if a == 0:
                continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def brent(n):
    """A proper factor of composite n via Brent's Pollard-Rho."""
    gcd = math.gcd
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    """Add the prime factorisation of n into dict out (prime -> exp)."""
    if n == 1:
        return
    g = math.gcd(n, PRIMORIAL)
    if g > 1:
        for p in SMALL:
            if p * p > n:
                break
            if n % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                out[p] = out.get(p, 0) + e
                if n == 1:
                    return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    r = math.isqrt(n)
    if r * r == n:
        sub = {}
        factor(r, sub)
        for p, e in sub.items():
            out[p] = out.get(p, 0) + 2 * e
        return
    d = brent(n)
    factor(d, out)
    factor(n // d, out)


def sigma(n):
    fac = {}
    factor(n, fac)
    total = 1
    for p, e in fac.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    names = []
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    if names:
        stem = names[0][:-3]
        with open(os.path.join("/input", names[0]), "rb") as fh:
            data = fh.read()
    else:
        stem = None
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    values = nums[1 : 1 + nums[0]]
    cache = {}
    lines = []
    for v in values:
        if v not in cache:
            cache[v] = sigma(v)
        lines.append(str(cache[v]))
    text = "\n".join(lines) + "\n"
    if stem is not None:
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", stem + ".out"), "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
