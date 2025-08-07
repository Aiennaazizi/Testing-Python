from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    def visit(self, url="https://ui-pb-deva-wakanda4ever.pony-castor.ts.net/login"):
        """Navigates to the login page"""
        self.driver.get(url)

    def login(self, email, password):
        """Enters the email and password and clicks login button"""
        self.enter_text(By.ID, "loginId", email)
        self.enter_text(By.ID, "password", password)
        self.click_login_button()

    def click_login_link(self):
        """Clicks the 'Login' link"""
        self.click(By.LINK_TEXT, "Login")

    def click_login_button(self):
        """Clicks the 'Login' button to submit the form"""
        self.click(By.CSS_SELECTOR, 'button[type="submit"]')

    def get_email_error(self):
        """Returns the error message for the email field"""
        return self.get_text(By.ID, "loginId-helper-text")

    def get_password_error(self):
        """Returns the error message for the password field"""
        return self.get_text(By.ID, "password-helper-text")

    def get_general_error(self):
        """Returns any general error messages (e.g., login errors)"""
        return self.get_text(By.CLASS_NAME, "MuiAlert-message")

    def get_toast_error_message(self):
        """Returns error message from toast notifications"""
        return self.get_text(By.CLASS_NAME, "Toastify__toast-body")
