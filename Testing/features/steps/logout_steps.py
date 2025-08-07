from behave import given, when, then
from selenium.webdriver.chrome import webdriver

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from utils.data_loader import get_valid_credentials
from pages.login_page import LoginPage
from pages.base_page import BasePage


@given("the user logged in as a valid user")
def step_logged_in_user(context):
    # Initialize driver if not already done (handled in environment.py)
    if not hasattr(context, 'driver'):
        context.driver = webdriver.Chrome()
        context.driver.maximize_window()

    # Get credentials from JSON file
    credentials = get_valid_credentials()

    # Initialize pages
    context.login_page = LoginPage(context.driver)
    context.base_page = BasePage(context.driver)

    # Perform login
    context.login_page.visit("https://ui-pb-deva-wakanda4ever.pony-castor.ts.net/")
    context.login_page.click_login_link()
    context.login_page.login(credentials['email'], credentials['password'])
    WebDriverWait(context.driver, 15).until(EC.url_contains("/dashboard"))


@when('the user click the "Logout" button')
def step_user_logs_out(context):
    context.base_page.click_logout_button()


@then("the user should be redirected to the homepage")
def step_verify_logout(context):
    context.base_page.wait_until_logged_out()
    assert context.driver.title == "Coreium"
    # Don't quit driver here - let environment.py handle it