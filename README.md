# AutoShop-Playwright

End-to-end UI and API test automation framework for [Automation Exercise](https://automationexercise.com), built with **Python**, **Playwright**, **Pytest**, and **Jenkins CI/CD**.

## Tech Stack
- **Language:** Python 3
- **Automation:** Playwright (Chromium)
- **Test Runner:** Pytest (`pytest-playwright`, `pytest-html`, `pytest-rerunfailures`)
- **Design Pattern:** Page Object Model (POM)
- **CI/CD:** Jenkins Pipeline (`Jenkinsfile`)

## Project Structure
```text
AutoShop-Playwright/
├── api_tests/          # API test cases (Auth, Products)
├── pages/              # Page Object classes (Home, Products, Cart, Checkout, etc.)
├── tests/              # UI E2E test cases
├── conftest.py         # Pytest fixtures & browser setup
├── pytest.ini          # Pytest configuration & HTML reporting
├── requirements.txt    # Project dependencies
└── Jenkinsfile         # Jenkins CI pipeline definition
