# QA Tests - Test Automation Framework

Pytest + Playwright test automation framework for QA App.

## Features

- **GUI Tests** - Playwright browser automation (Chromium, Firefox, WebKit)
- **API Tests** - REST API testing with custom clients
- **Hybrid Tests** - Combined GUI + API tests
- **Allure Reporting** - Beautiful HTML test reports with screenshots
- **Page Object Model** - Maintainable test structure
- **Automatic Reruns** - Flaky test handling
- **Screenshot on Failure** - Automatic screenshots attached to reports

## Prerequisites

- Python 3.9+
- pip
- Allure CLI (for generating reports)

## Setup

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd qa-tests
```

2. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
playwright install
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your configuration
```

## Running Tests

**Run all tests:**
```bash
pytest
```

**Run specific test suite:**
```bash
pytest tests/GUI/          # GUI tests only
pytest tests/API/          # API tests only
pytest tests/Hybrid/       # Hybrid tests only
```

**Run with specific browser:**
```bash
pytest --browser firefox
pytest --browser webkit
```

**Run in headless mode:**
```bash
pytest --headless
```

## Allure Reports

**Generate and view report:**
```bash
allure serve allure-results
```

**Generate static report:**
```bash
allure generate allure-results -o allure-report --clean
```

## Project Structure

```
qa-tests/
├── api_clients/          # API client classes
├── page_objects/         # Page Object Model classes
├── tests/
│   ├── API/             # API tests
│   ├── GUI/             # GUI tests
│   └── Hybrid/          # Combined tests
├── .env.example         # Environment template
├── pytest.ini           # Pytest configuration
└── requirements.txt     # Python dependencies
```

## Configuration

Edit `pytest.ini` for test configuration:
- Test reruns: `--reruns 1`
- Allure results directory: `--alluredir=allure-results`
- Verbosity and logging settings

## Environment Variables

See `.env.example` for all available configuration options.

## Contributing

1. Create feature branch
2. Add tests
3. Ensure all tests pass
4. Submit pull request