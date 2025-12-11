import pytest
import allure
from playwright.sync_api import Page, expect
from page_objects.login_page import LoginPage


@allure.feature("Authentication")
class TestLogin:

    @pytest.mark.smoke
    @allure.story("Successful Login")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("User can login with valid credentials")
    @allure.description("Test verifies that user can successfully login with correct username and password")
    def test_login_success(self, page, base_url, test_credentials):
        with allure.step("Open login page"):
            login_page = LoginPage(page)
            login_page.navigate_to(f"{base_url}/login/")

        with allure.step(f"Login with username: {test_credentials['username']}"):
            login_page.login(test_credentials['username'], test_credentials['password'])

        with allure.step("Verify user is redirected to dashboard"):
            page.wait_for_url(f"{base_url}/", timeout=10000)
            assert page.url == f"{base_url}/"

    @allure.story("Invalid Login")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("User cannot login with invalid credentials")
    @allure.description("Test verifies that error message is shown when user tries to login with incorrect credentials")
    def test_login_invalid(self, page, base_url):
        with allure.step("Open login page"):
            login_page = LoginPage(page)
            login_page.navigate_to(f"{base_url}/login/")

        with allure.step("Attempt login with invalid credentials"):
            login_page.login("invalid", "invalid")

        with allure.step("Verify error message is displayed"):
            expect(login_page.locate(LoginPage.MESSAGE_LOGIN_ERROR)).to_be_visible(timeout=login_page.timeout)

        with allure.step("Verify user remains on login page"):
            assert page.url == f"{base_url}/login/"

