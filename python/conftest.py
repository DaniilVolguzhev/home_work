import logging

import pytest

# Hooks
def pytest_addoption(parser):
    parser.addoption(
        "--run-slow",
        action="store_true",
        default=False,
        help="Include slow tests (e.g. nth_prime(100_000_000), ~3 min).",
    )


def pytest_configure(config):
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
        datefmt="%H:%M:%S",
    )

# Fixtures

@pytest.fixture
def logger(request) -> logging.Logger:
    """Return a logger named after the currently running test."""
    return logging.getLogger(request.node.name)


# Helpers

def parametrize_cases(cases: list) -> pytest.MarkDecorator:
    """Build a pytest.mark.parametrize decorator from a list of case dicts."""
    return pytest.mark.parametrize(
        "case",
        cases,
        ids=[c["description"] for c in cases],
    )