
import logging
import time
import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st
from conftest import parametrize_cases
from data_manager import  FAST_CASES, PERFORMANCE_CASES, SLOW_CASES
from sieve import Sieve
from helper import run_case, is_prime




# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

@parametrize_cases(FAST_CASES)
def test_sieve_nth_prime(logger: logging.Logger, case: dict) -> None:
    run_case(logger, Sieve(), case)


@parametrize_cases(SLOW_CASES)
def test_sieve_nth_prime_slow(request, logger: logging.Logger, case: dict) -> None:
    if not request.config.getoption("--run-slow"):
        pytest.skip("slow test — pass --run-slow to enable")
    run_case(logger, Sieve(), case)


@parametrize_cases(PERFORMANCE_CASES)
def test_sieve_nth_prime_performance(logger: logging.Logger, case: dict) -> None:
    index, expected, max_seconds, description = (
        case["index"], case["expected"], case["max_seconds"], case["description"]
    )

    start = time.monotonic()
    result = Sieve().nth_prime(index)
    elapsed = time.monotonic() - start

    try:
        assert result == expected
        logger.info("Performance test '%s' passed — nth_prime(%d) returned %d in %.3f seconds",
                    description, index, result, elapsed)
    except AssertionError:
        logger.error("Performance test '%s' failed — expected %d but got %d",
                     description, expected, result)
        raise

    try:
        assert elapsed < max_seconds
        logger.info("Performance test '%s' passed — completed in %.3f seconds, limit is %.1f seconds",
                    description, elapsed, max_seconds)
    except AssertionError:
        logger.error("Performance test '%s' failed — took %.3f seconds but limit is %.1f seconds",
                     description, elapsed, max_seconds)
        raise

@pytest.mark.fuzz
@given(index=st.integers(min_value=0, max_value=10_000))
@settings(max_examples=200, suppress_health_check=[HealthCheck.function_scoped_fixture])
def test_fuzz_result_is_prime(logger: logging.Logger, index: int) -> None:
    """Random valid indices — result must always be a genuine prime number."""
    logger.debug("Fuzz test running — calling nth_prime(%d)", index)

    result = Sieve().nth_prime(index)

    logger.debug("Fuzz test — nth_prime(%d) returned %d, checking if prime", index, result)

    try:
        assert is_prime(result)
        logger.info("Fuzz test passed — nth_prime(%d) returned %d which is a valid prime",
                    index, result)
    except AssertionError:
        logger.error("Fuzz test failed — nth_prime(%d) returned %d which is NOT a prime",
                     index, result)
        raise



    #navigate in python folder and run command to run all tests exclude slow tests$ python -m pytest test_sieve.py -v --alluredir=allure-results
    #navigate in python folder and run command to run all tests$ python -m pytest test_sieve.py -v --run-slow --alluredir=allure-results
   # then for getting test report run this command $ python -m pytest allure serve allure-results