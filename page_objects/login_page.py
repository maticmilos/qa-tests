from page_objects.base_page import BasePage

class LoginPage(BasePage):
    USERNAME = '[data-test="username"]'
    PASSWORD = '[data-test="password"]'
    BUTTON_LOGIN = '[data-test="login-button"]'
    LINK_REGISTER = '[data-test="register-link"]'
    MESSAGE_LOGIN_ERROR = 'div[class="message error"]'

    def login(self, username, password):
        self.fill(locator=self.USERNAME, text=username)
        self.fill(locator=self.PASSWORD, text=password)
        self.click(locator=self.BUTTON_LOGIN)

