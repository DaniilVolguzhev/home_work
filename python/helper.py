from data_manager import ERROR_MAP
import logging
import time
import pytest
from sieve import Sieve


def is_prime(n: int) -> bool:
    """Primality check used to verify fuzz test results."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    return all(n % i != 0 for i in range(3, int(n ** 0.5) + 1, 2))


def run_case(logger: logging.Logger, sieve: Sieve, case: dict) -> None:
    """Run a single case — handles both error-expected and value-expected cases."""
    index = case["index"]
    expected = case["expected"]
    expected_error = case["expected_error"]
    description = case["description"]

    if expected_error is not None:
        error_class = ERROR_MAP[expected_error]
        try:
            sieve.nth_prime(index)
            logger.error("Test '%s' failed — expected %s to be raised but no error was raised",
                         description, expected_error)
            pytest.fail(f"Expected {expected_error} but no exception was raised")
        except error_class:
            logger.info("Test '%s' passed — nth_prime(%s) correctly raised %s",
                        description, index, expected_error)
    else:
        start = time.monotonic()
        result = sieve.nth_prime(index)
        elapsed = time.monotonic() - start
        try:
            assert result == expected
            logger.info("Test '%s' passed — nth_prime(%s) returned %d in %.3f seconds",
                        description, index, result, elapsed)
        except AssertionError:
            logger.error("Test '%s' failed — expected value %d but actual value was %d in %.3f seconds",
                         description, expected, result, elapsed)
            raise
