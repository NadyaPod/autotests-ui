# UI Course Automation Tests

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/uv-DE5FE9?style=flat-square&logo=uv&logoColor=white)](https://docs.astral.sh/uv/)
[![Playwright](https://img.shields.io/badge/Playwright-45BA4B?style=flat-square&logo=playwright&logoColor=white)](https://playwright.dev/python/)
[![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![Ruff](https://img.shields.io/badge/Ruff-D7FF64?style=flat-square&logo=ruff&logoColor=black)](https://docs.astral.sh/ruff/)
[![pre-commit](https://img.shields.io/badge/pre--commit-FAB040?style=flat-square&logo=pre-commit&logoColor=black)](https://pre-commit.com/)
[![Allure](https://img.shields.io/badge/Allure_Report-FF69B4?style=flat-square)](https://nadyapod.github.io/autotests-ui/)
[![CI](https://img.shields.io/github/actions/workflow/status/NadyaPod/autotests-ui/tests.yml?branch=main&label=CI&style=flat-square&logo=githubactions&logoColor=white)](https://github.com/NadyaPod/autotests-ui/actions/workflows/tests.yml)

This project implements automated tests for
the [UI Course Test Application](https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login). The
tests are written using **Python**, **Pytest**, **Allure** and **Playwright**. Project dependencies are managed with **uv**.
The test application's source code is available
on [GitHub](https://github.com/Nikita-Filonov/qa-automation-engineer-ui-course).

## Project Overview

The goal of this project is to automate the testing of the UI Course application. The automated tests verify various
functionalities of the application to ensure its stability and correctness. The project structure follows best practices
for organizing test code with clear, maintainable scripts.

## Getting Started

### Clone the Repository

To get started, clone the project repository using Git:

```bash
git clone https://github.com/NadyaPod/autotests-ui.git
cd autotests-ui
```

### Install uv

This project uses [uv](https://docs.astral.sh/uv/) for Python version and dependency management.

#### Linux / macOS

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### Windows (PowerShell)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify the installation:

```bash
uv --version
```

### Install Dependencies

Install the project dependencies using uv:

```bash
uv sync
```

uv automatically selects a compatible Python interpreter, creates a virtual environment (`.venv`) and installs the project dependencies using `pyproject.toml` and `uv.lock`.

### Activate the Virtual Environment

#### Linux / macOS

```bash
source .venv/bin/activate
```

#### Windows (PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

#### Windows (Git Bash)

```bash
source .venv/Scripts/activate
```

### Install Playwright Browsers

Install the browsers required by Playwright:

```bash
playwright install
```

On Linux, you may also need to install system dependencies:

```bash
playwright install --with-deps
```

### Project Configuration

The project uses Pydantic Settings to load configuration from the `.env` file located in the project root.

You can customize the following settings:

- `APP_URL` — the base URL of the application under test.
- `HEADLESS` — whether browsers run in headless mode.
- `BROWSERS` — the list of browsers used for testing.
- `TEST_USER` — test user credentials.
- `TEST_DATA` — paths to test data files.

The default configuration is already provided in the `.env` file.

### Running the Tests with Allure Report Generation

To run the regression tests and generate Allure results, use the following command:

```bash
pytest -m "regression" --alluredir=./allure-results
```

To run the tests in parallel:

```bash
pytest -m "regression" --alluredir=./allure-results --numprocesses 2
```

### Viewing the Allure Report

Make sure that the [Allure CLI](https://allurereport.org/docs/install/) is installed.

After the tests have been executed, you can generate and view the Allure report with:

```bash
allure serve allure-results
```

This command will open the Allure report in your default web browser.

## CI/CD

The project uses GitHub Actions to automatically run UI tests, generate UI Coverage and Allure reports, and publish the Allure report to GitHub Pages.
The latest published Allure report is available on [GitHub Pages](https://nadyapod.github.io/autotests-ui/).