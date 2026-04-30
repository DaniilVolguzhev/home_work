import os
import sys


def open_allure_report() -> None:
    # Build pytest command — pass through any extra flags (as --run-slow)
    extra_args = " ".join(sys.argv[1:])
    pytest_cmd = f"python -m pytest test_sieve.py -v --alluredir=allure-results {extra_args}"

    print(f"\n▶  Running tests: {pytest_cmd}\n")
    os.system(pytest_cmd)

    print("\n▶  Generating Allure report...\n")
    os.system("allure generate allure-results --clean -o allure-report")

    print("\n▶  Opening report in browser...\n")
    os.system("allure open allure-report")


if __name__ == "__main__":
    open_allure_report()