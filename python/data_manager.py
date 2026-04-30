from pathlib import Path
import json
# Load test cases from data file cases.json

_CASES_FILE = Path(__file__).parent / "cases.json"

with _CASES_FILE.open() as f:
    _cases = json.load(f)

FAST_CASES = _cases["fast_cases"]
SLOW_CASES = _cases["slow_cases"]
PERFORMANCE_CASES = _cases["performance_cases"]

ERROR_MAP = {
    "ValueError": ValueError,
    "TypeError": TypeError,
}