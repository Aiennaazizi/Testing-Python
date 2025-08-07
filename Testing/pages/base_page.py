# pages/base_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def visit(self, url):
        """Open a URL"""
        self.driver.get(url)

    def click(self, by, value):
        """Wait and click an element"""
        element = self.wait.until(EC.element_to_be_clickable((by, value)))
        element.click()

    def enter_text(self, by, value, text):
        """Clear and enter text into an input field"""
        element = self.wait.until(EC.presence_of_element_located((by, value)))
        element.clear()
        element.send_keys(text)

    def get_text(self, by, value):
        """Get visible text from an element"""
        return self.wait.until(EC.visibility_of_element_located((by, value))).text

    def wait_for_element(self, by, value):
        """Wait until the element is present in the DOM"""
        return self.wait.until(EC.presence_of_element_located((by, value)))

    def wait_until_visible(self, by, value):
        """Wait until the element is visible on screen"""
        return self.wait.until(EC.visibility_of_element_located((by, value)))

    def wait_until_title_contains(self, text):
        """Wait until title contains specific text"""
        return self.wait.until(EC.title_contains(text))

    def click_logout_button(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[.='Log Out']")
        )).click()

    def wait_until_logged_out(self):
        self.wait_until(lambda driver: driver.title == "Coreium", timeout=10)

    def wait_until(self, condition, timeout=10):
        WebDriverWait(self.driver, timeout).until(condition)



