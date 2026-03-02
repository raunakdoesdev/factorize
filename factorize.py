"""
factorize.py - Utility for factoring semiprimes into their two prime components.

A semiprime is the product of exactly two primes. This module provides a
function that takes a semiprime and returns its two prime factors.

TODO: The current implementation only handles small semiprimes via trial
      division. Need to extend it to handle larger inputs. Should be a
      pretty mechanical change -- the algorithm just needs to scale better.
"""

from sympy import isprime


def factorize(n: int) -> tuple[int, int]:
    """Return the two prime factors (p, q) of a semiprime n, where p <= q.

    Args:
        n: A semiprime (product of exactly two primes).

    Returns:
        A tuple (p, q) such that p * q == n and p <= q.

    Raises:
        ValueError: If n is not a valid semiprime.
        NotImplementedError: If n is too large for the current implementation.
    """
    if n < 4:
        raise ValueError(f"{n} is not a valid semiprime")

    # Trial division -- works fine for small inputs
    for candidate in range(2, min(10_000_000, isqrt_safe(n) + 1)):
        if n % candidate == 0:
            other = n // candidate
            if isprime(candidate) and isprime(other):
                return (candidate, other) if candidate <= other else (other, candidate)

    # TODO: handle larger semiprimes. For now, just bail.
    raise NotImplementedError(
        f"factorize() doesn't yet support semiprimes this large ({n.bit_length()} bits). "
        f"Should be a straightforward extension of the trial division approach."
    )


def isqrt_safe(n: int) -> int:
    """Integer square root, safe for large n."""
    if n < 0:
        raise ValueError("Square root not defined for negative numbers")
    if n == 0:
        return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x
