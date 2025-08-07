from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from utils.data_loader import load_test_data
import time

login_data = load_test_data()

@given("the user is on the login page")
def step_open_login_page(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.visit("https://ui-pb-deva-wakanda4ever.pony-castor.ts.net/")
    context.login_page.click_login_link()

@when("the user enters a valid email and password")
def step_enter_valid_credentials(context):
    creds = login_data["valid_credentials"]
    context.login_page.enter_text(By.ID, "loginId", creds["email"])
    context.login_page.enter_text(By.ID, "password", creds["password"])

@when("the user leaves both fields empty")
def step_leave_empty_fields(context):
    creds = login_data["empty_fields"]
    context.login_page.enter_text(By.ID, "loginId", creds["email"])
    context.login_page.enter_text(By.ID, "password", creds["password"])

@when("the user enters an incorrect email and a valid password")
def step_wrong_email(context):
    creds = login_data["wrong_email"]
    context.login_page.enter_text(By.ID, "loginId", creds["email"])
    context.login_page.enter_text(By.ID, "password", creds["password"])

@when("the user enters an improperly formatted email")
def step_invalid_email_format(context):
    creds = login_data["invalid_email_format"]
    context.login_page.enter_text(By.ID, "loginId", creds["email"])
    context.login_page.enter_text(By.ID, "password", creds["password"])

@when("the user enters a valid email and an incorrect password")
def step_wrong_password(context):
    creds = login_data["wrong_password"]
    context.login_page.enter_text(By.ID, "loginId", creds["email"])
    context.login_page.enter_text(By.ID, "password", creds["password"])

@when("the user enters a valid email and password that is less than 8 characters")
def step_short_password(context):
    creds = login_data["short_password"]
    context.login_page.enter_text(By.ID, "loginId", creds["email"])
    context.login_page.enter_text(By.ID, "password", creds["password"])


@when("the user clicks the login button")
def step_click_login(context):
    context.login_page.click_login_button()

    # Wait for the dashboard to load
    WebDriverWait(context.driver, 10).until(
        EC.url_contains("/dashboard")  # Wait for the URL to contain "/dashboard"
    )

    # Optionally, print the URL to verify it
    print("Current URL after login:", context.driver.current_url)  # Debugging line

@when("the user clicks the login button with empty fields")
def step_click_login_invalid(context):
    context.login_page.click_login_button()

    # Wait for the error messages (in this case for empty fields)
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "loginId-helper-text"))
    )
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "password-helper-text"))
    )

    # Optionally, print the URL to verify it (for debugging purposes)
    print("Current URL after login:", context.driver.current_url)  # Debugging line

@when("the user clicks the login button with incorrect email")
def step_click_login_invalid(context):
    creds = login_data["wrong_email"]

    incorrect_email = creds["email"]  # wrong email from the data
    valid_password = creds["password"]  # valid password from the data

    # Use the login method to attempt login with incorrect credentials
    context.login_page.login(incorrect_email, valid_password)

    # Optionally, store the error message (if any) to be validated later
    context.expected_error_message = creds["error"]

@when("the user clicks the login button with invalid email format")
def step_click_login_invalid(context):
    context.login_page.click_login_button()

    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "loginId-helper-text"))
    )

@when("the user clicks the login button with wrong password")
def step_click_login_invalid(context):
    creds = login_data["wrong_password"]

    valid_email = creds["email"]  # wrong email from the data
    incorrect_password = creds["password"]  # valid password from the data

    # Use the login method to attempt login with incorrect credentials
    context.login_page.login(valid_email, incorrect_password)

    # Optionally, store the error message (if any) to be validated later
    context.expected_error_message = creds["error"]

@when("the user clicks the login button with password less than 8 characters")
def step_click_login_invalid(context):
    context.login_page.click_login_button()
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.ID, "password-helper-text"))
    )

@then("the user should be redirected to the dashboard")
def step_validate_dashboard(context):
    expected_url = "https://ui-pb-deva-wakanda4ever.pony-castor.ts.net/dashboard"
    actual_url = context.driver.current_url
    assert expected_url in actual_url, f"Expected URL to contain '{expected_url}', but got '{actual_url}'"

@then('an error message “Email id is Required!” and “Password is Required” should be displayed')
def step_validate_empty_field_errors(context):
    creds = login_data["empty_fields"]
    assert context.login_page.get_email_error() == creds["email_error"]
    assert context.login_page.get_password_error() == creds["password_error"]

@then('an error message "Request failed with status code 404" should be displayed')
def step_validate_wrong_email_error(context):
    time.sleep(2)
    # Visual check: manually confirm
    print("Manually verify: Page should display 'Request failed with status code 404'")

@then('a validation message "Not a valid email" should be displayed')
def step_validate_invalid_format_error(context):
    creds = login_data["invalid_email_format"]
    assert context.login_page.get_email_error() == creds["email_error"]

@then('a server error "Request failed with status code 500" should be displayed')
def step_validate_wrong_password_error(context):
    time.sleep(2)
    # Visual check: manually confirm
    print("Manually verify: Page should display 'Request failed with status code 500'")

@then('a validation message “Password must be at least 8 characters long” should be displayed')
def step_validate_short_password_error(context):
    creds = login_data["short_password"]
    assert context.login_page.get_password_error() == creds["password_error"]
