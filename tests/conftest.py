import time

import pytest
import os
import allure
from dotenv import load_dotenv

from page_objects.login_page import LoginPage

load_dotenv()

headless_env = os.getenv("HEADLESS", "false").lower() == "true"

def pytest_addoption(parser):
    parser.addoption(
        "--headless", action="store_true", default=headless_env,
        help="Run tests in headless mode"
    )

@pytest.fixture(scope="session")
def browser_type_launch_args(pytestconfig):
    # Ovo se koristi od strane pytest-playwright
    headless = pytestconfig.getoption("--headless")
    return {"headless": headless == True}

@pytest.fixture(scope="session")
def browser_context_args():
    """Set default timeout for all Playwright operations"""
    return {
        "viewport": {"width": 1920, "height": 1080},
    }

@pytest.fixture(scope="function")
def page(page):
    """Override page fixture to set shorter default timeout"""
    page.set_default_timeout(10000)  # 5 seconds instead of 30
    return page

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", "http://localhost:8000")

@pytest.fixture(scope="session")
def api_base_url():
    return os.getenv("API_BASE_URL", "http://localhost:8000/api")

@pytest.fixture(scope="session")
def test_credentials():
    return {
        'username': os.getenv('TEST_USERNAME', 'testuser'),
        'password': os.getenv('TEST_PASSWORD', 'testpass123')
    }

@pytest.fixture(scope="function")
def authenticated_page(page, base_url, test_credentials):
    login_page = LoginPage(page)
    login_page.navigate_to(f"{base_url}/login")
    login_page.login(test_credentials['username'], test_credentials['password'])
    page.wait_for_url(f"{base_url}", timeout=12000)
    return page

# Screenshot on failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == 'call' and report.failed:
        if 'page' in item.funcargs:
            import os
            os.makedirs('screenshots', exist_ok=True)
            page = item.funcargs['page']
            screenshot_name = f"screenshots/failure_{item.name}.png"

            # Take screenshot as PNG bytes
            screenshot_bytes = page.screenshot()

            # Save to file (for local debugging)
            with open(screenshot_name, 'wb') as f:
                f.write(screenshot_bytes)
            print(f"Screenshot saved: {screenshot_name}")

            # Attach to Allure report
            allure.attach(
                screenshot_bytes,
                name=f"Screenshot: {item.name}",
                attachment_type=allure.attachment_type.PNG
            )


# ==================== API Client Fixtures ====================

@pytest.fixture(scope="function")
def auth_client(api_base_url):
    """Auth client for JWT authentication"""
    from api_clients.auth_client import AuthClient
    return AuthClient(api_base_url)


@pytest.fixture(scope="function")
def authenticated_api_client(api_base_url, test_credentials, auth_client):
    """API client with JWT authentication already set up"""
    from api_clients.base_api_client import BaseAPIClient

    # Get JWT token
    access_token = auth_client.authenticate(
        test_credentials['username'],
        test_credentials['password']
    )

    # Create client and set token
    client = BaseAPIClient(api_base_url)
    client.set_jwt_token(access_token)

    return client


@pytest.fixture(scope="function")
def features_client(authenticated_api_client):
    """Features API client with authentication"""
    from api_clients.features_client import FeaturesClient

    # Create features client and copy JWT token from authenticated client
    client = FeaturesClient(authenticated_api_client.base_url)
    if authenticated_api_client.jwt_token:
        client.set_jwt_token(authenticated_api_client.jwt_token)

    return client


@pytest.fixture(scope="function")
def testcases_client(authenticated_api_client):
    """TestCases API client with authentication"""
    from api_clients.testcases_client import TestCasesClient

    client = TestCasesClient(authenticated_api_client.base_url)
    if authenticated_api_client.jwt_token:
        client.set_jwt_token(authenticated_api_client.jwt_token)

    return client


@pytest.fixture(scope="function")
def testplans_client(authenticated_api_client):
    """TestPlans API client with authentication"""
    from api_clients.testplans_client import TestPlansClient

    client = TestPlansClient(authenticated_api_client.base_url)
    if authenticated_api_client.jwt_token:
        client.set_jwt_token(authenticated_api_client.jwt_token)

    return client


@pytest.fixture(scope="function")
def testruns_client(authenticated_api_client):
    """TestRuns API client with authentication"""
    from api_clients.testruns_client import TestRunsClient

    client = TestRunsClient(authenticated_api_client.base_url)
    if authenticated_api_client.jwt_token:
        client.set_jwt_token(authenticated_api_client.jwt_token)

    return client
