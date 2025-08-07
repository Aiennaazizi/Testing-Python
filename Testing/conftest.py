# conftest.py

import os
import time
import pytest
import allure

from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def logged_in_user(driver):
    login = LoginPage(driver)
    login.visit("https://ui-pb-deva-wakanda4ever.pony-castor.ts.net/")
    login.login("aiennatest@gmail.com", "Zafirah@28")
    yield driver


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call":
        driver = item.funcargs.get("driver") or item.funcargs.get("logged_in_user")
        if driver is None:
            return

        # Wait for body to be present (so screenshot isn't blank)
        try:
            WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            time.sleep(1)  # Let any animations finish
        except Exception:
            pass

        # Create directory per steps outcome (passed/failed)
        status = "passed" if rep.outcome == "passed" else "failed"
        screenshots_dir = f"reports/screenshots/{status}"
        os.makedirs(screenshots_dir, exist_ok=True)

        # Save screenshot
        test_name = item.name
        time_stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        screenshot_file = f"{screenshots_dir}/{test_name}_{time_stamp}.png"
        driver.save_screenshot(screenshot_file)

        # Attach to Allure
        with open(screenshot_file, "rb") as image_file:
            allure.attach(
                image_file.read(),
                name=f"{test_name}_{status}_screenshot",
                attachment_type=allure.attachment_type.PNG
            )
