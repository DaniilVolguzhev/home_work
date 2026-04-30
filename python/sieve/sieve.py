import math
from typing import List

# Size of each segment (only odd numbers)
_SEGMENT_SIZE = 1 << 19

# Shared cache
_primes: List[int] = [2, 3]
_sieve_limit = 3


class Sieve:
    def nth_prime(self, n: int) -> int:
        return prime(n)


def prime(n: int) -> int:
    if not isinstance(n, int):
        raise TypeError(f"Index must be an integer, got {type(n).__name__!r}")
    if n < 0:
        raise ValueError(f"Index must be non-negative, got {n}")

    _extend_to(n)
    return _primes[n]


def _extend_to(n: int) -> None:
    global _sieve_limit

    while len(_primes) <= n:
        low = _sieve_limit + 2
        high = low + _SEGMENT_SIZE * 2 - 2

        _bootstrap_small_primes(math.isqrt(high))

        size = (high - low) // 2 + 1
        sieve = bytearray(size)  # 0 = prime, 1 = composite

        for p in _primes:
            if p == 2:
                continue
            if p * p > high:
                break

            # find first multiple of p in [low, high]
            start = ((low + p - 1) // p) * p
            if start % 2 == 0:
                start += p

            j = (start - low) // 2
            while j < size:
                sieve[j] = 1
                j += p

        for i in range(size):
            if not sieve[i]:
                _primes.append(low + 2 * i)

        _sieve_limit = high


def _bootstrap_small_primes(limit: int) -> None:
    global _sieve_limit

    if _sieve_limit >= limit or limit < 2:
        return

    composite = bytearray(limit + 1)
    composite[0] = composite[1] = 1

    for i in range(2, int(math.isqrt(limit)) + 1):
        if not composite[i]:
            for j in range(i * i, limit + 1, i):
                composite[j] = 1

    for i in range(_primes[-1] + 1, limit + 1):
        if not composite[i]:
            _primes.append(i)

    _sieve_limit = max(_sieve_limit, limit)