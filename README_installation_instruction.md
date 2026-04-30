# Prime Number Sieve — QA Automation Project

Implementation of the **Segmented Sieve of Eratosthenes** with a full test suite
including parametrized, performance, boundary, negative, and fuzz tests.

---

## Project Structure

```
python/
├── sieve.py          # prime number implementation
├── test_sieve.py     # test suite
├── conftest.py       # pytest fixtures and helpers
├── data_manager.py   # loads test data from cases.json
├── helper.py         # shared helpers: run_case, is_prime
├── cases.json        # test case data
└── run_report.py     # generates Allure HTML report automatically
```

---

## To run the tests you will need to install dependencies inside the Python folder via terminal

```bash
cd python
```

## 1. Install Python dependencies:
```bash
pip3 install -r requirements.txt
```
---

## 2. Install Allure CLI

Allure CLI is required to generate and open HTML reports.
It requires **Java** to be installed first.

---

### Windows

#### Step 1 — Install Java

1. Download the Windows x64 `.msi` installer from https://adoptium.net
2. Run the installer
3. On the **Custom Setup** screen find **"Set JAVA_HOME variable"** and enable it:
   - Click the icon next to it
   - Select **"Will be installed on local hard drive"**
4. Complete the installation
5. Restart PowerShell
6. Verify Java is installed:
```powershell
java -version
echo $env:JAVA_HOME
```

#### Step 2 — Install Scoop

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
irm get.scoop.sh | iex
```

#### Step 3 — Install Allure via Scoop

```powershell
scoop install allure
```

#### Step 4 — Verify Allure

```powershell
allure --version
```

---

### Mac

#### Step 1 — Install Java

```bash
brew install --cask temurin
```

#### Step 2 — Set JAVA_HOME

Add this line to your `~/.zshrc` or `~/.bash_profile`:

```bash
export JAVA_HOME=$(/usr/libexec/java_home)
```

Then reload it:

```bash
source ~/.zshrc
```

#### Step 3 — Install Allure via Homebrew

```bash
brew install allure
```

#### Step 4 — Verify Allure

```bash
allure --version
```

---

## 3. Run Tests

Navigate to the `python` folder first:

```bash
cd python
```

**Run all fast tests (excludes slow without creating allure report/with creating the report):**
```bash
python -m pytest test_sieve.py -v
python -m pytest test_sieve.py -v --alluredir=allure-results
```

**Run all tests including slow (~3 min)(without creating allure report/with creating the report):**
```bash
python -m pytest test_sieve.py -v --run-slow
python -m pytest test_sieve.py -v --run-slow --alluredir=allure-results
```


**Run with live log output:**
```bash
python -m pytest test_sieve.py -v --log-cli-level=INFO
```

---

## 4. Generate Allure HTML Report

### Option 1 — Three steps manually

**Step 1 — Run tests and collect results:**
```bash
python -m pytest test_sieve.py -v --alluredir=allure-results
```

**Step 2 — Generate HTML report:**
```bash
allure generate allure-results --clean -o allure-report
```

**Step 3 — Open report in browser:**
```bash
allure open allure-report
```

---

### Option 2 — One command using run_report.py

```bash
# Fast tests only
python run_report.py

# Include slow 100M prime test (~3 min)
python run_report.py --run-slow
```

This runs all three steps automatically and opens the report in your browser.

---

## Test Categories

| Category | Description |
|---|---|
| **Fast** | Required outcomes, boundary, negative, and edge cases |
| **Performance** | Correctness + time threshold assertions |
| **Fuzz** | Property-based tests using Hypothesis (200+ random inputs) |
| **Slow** | 100 millionth prime — opt-in with `--run-slow` |

---

## Required Test Outcomes

These values must never change:

| `nth_prime(n)` | Expected |
|---|---|
| `nth_prime(0)` | `2` |
| `nth_prime(19)` | `71` |
| `nth_prime(99)` | `541` |
| `nth_prime(500)` | `3,581` |
| `nth_prime(986)` | `7,793` |
| `nth_prime(2,000)` | `17,393` |
| `nth_prime(1,000,000)` | `15,485,867` |
| `nth_prime(10,000,000)` | `179,424,691` |
