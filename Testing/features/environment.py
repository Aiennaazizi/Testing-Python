import os
import time
from datetime import datetime
import allure
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from pages.config_page import ConfigDataPage
from pages.login_page import LoginPage


def before_scenario(context, scenario):
    """
    This hook is executed before each scenario starts.
    It initializes the WebDriver, maximizes the window,
    and initializes the page objects (LoginPage, ConfigDataPage).
    """
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()
    context.base_url = "https://ui-pb-deva-wakanda4ever.pony-castor.ts.net/"

    # Initialize page objects
    context.login_page = LoginPage(context.driver)
    context.config_page = ConfigDataPage(context.driver)

    # You can also attach some initial info to Allure here, if needed
    allure.attach("Driver initialized", "Browser started successfully", allure.attachment_type.TEXT)


def after_scenario(context, scenario):
    """
    This hook is executed after each scenario finishes.
    It takes a screenshot if needed and closes the driver.
    """
    take_screenshot(context, scenario)

    # Ensure the driver is closed
    if hasattr(context, 'driver') and context.driver:
        context.driver.quit()


def take_screenshot(context, scenario):
    """
    Takes a screenshot after each scenario, attaches it to Allure report.
    Screenshots are saved in different folders based on the test result.
    """
    try:
        # Wait for the body tag to be present, ensuring the page has loaded
        WebDriverWait(context.driver, 5).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        # A short delay to ensure everything has rendered
        time.sleep(1)

        # Determine the status of the scenario (passed or failed)
        status = "passed" if scenario.status == "passed" else "failed"
        screenshots_dir = f"reports/screenshots/{status}"
        os.makedirs(screenshots_dir, exist_ok=True)

        # Create a file name for the screenshot
        test_name = scenario.name.replace(" ", "_")
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        screenshot_file = f"{screenshots_dir}/{test_name}_{timestamp}.png"

        # Capture the screenshot and save it
        context.driver.save_screenshot(screenshot_file)

        # Attach the screenshot to the Allure report
        with open(screenshot_file, "rb") as image_file:
            allure.attach(
                image_file.read(),
                name=f"{test_name}_{status}_screenshot",
                attachment_type=allure.attachment_type.PNG
            )
    except Exception as e:
        print(f"Screenshot failed: {e}")
        # Optionally log a failed screenshot attempt to Allure as well
        allure.attach(f"Screenshot failed: {e}", "Error", allure.attachment_type.TEXT)
