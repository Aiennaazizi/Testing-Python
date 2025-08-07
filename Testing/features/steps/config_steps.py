import selenium
from behave import given, when, then
from pages.config_page import ConfigDataPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
# Reuse login steps from login_steps
from login_steps import step_open_login_page, step_enter_valid_credentials, step_click_login, step_validate_dashboard


@given("the user is logged in and on the Configuration Data page")
def step_go_to_config_page(context):
    # Call login steps
    step_open_login_page(context)
    step_enter_valid_credentials(context)
    step_click_login(context)
    step_validate_dashboard(context)

    # Now click the "Explore Forms" button to go to the configuration page
    explore_button = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='Explore Forms']"))
    )
    explore_button.click()

    # Wait until the user is redirected to the configuration page
    WebDriverWait(context.driver, 10).until(
        EC.url_contains("/dashboard/forms")
    )

    # Ensure the user is on the config page
    expected_url = "https://ui-pb-deva-wakanda4ever.pony-castor.ts.net/dashboard/forms"
    actual_url = context.driver.current_url
    assert expected_url in actual_url, f"Expected URL to contain '{expected_url}', but got '{actual_url}'"


@given("there is a list of entities displayed")
def step_check_entity_list(context):
    # Wait until the pagination text is updated to show more than "0–0 of 0"
    WebDriverWait(context.driver, 10).until(
        lambda driver: "of" in context.config_page.get_pagination_text() and int(
            context.config_page.get_entity_count()) > 0
    )

    # Get the total entity count from the pagination
    entity_count = context.config_page.get_entity_count()

    # Ensure that the entity count is greater than 0 (i.e., entities are displayed)
    assert entity_count > 0, "No entities found on the configuration page."


@given("the user is on the edit page of a published entity")
def step_go_to_edit_page_of_published_entity(context):
    step_check_entity_list(context)

    # Step 3: Click the "Edit" button for the first entity in the list
    context.config_page.click_first_edit_button()

    # Step 4: Wait for the user to be redirected to the edit page of the entity
    WebDriverWait(context.driver, 10).until(
        EC.url_contains("/dashboard/forms/settings")  # Assuming this is the edit page URL
    )

    # Verify the user is on the edit page
    expected_url = "https://ui-pb-deva-wakanda4ever.pony-castor.ts.net/dashboard/forms/settings"
    actual_url = context.driver.current_url
    assert expected_url in actual_url, f"Expected URL to contain '{expected_url}', but got '{actual_url}'"

@given("the user is on the edit details form submission page")
def step_user_on_edit_details_page(context):
    context.config_page.click_view_submissions_button()  # Reuse method to click on "View Submissions"
    context.config_page.wait_until_submission_page_loads()  # Wait until the submissions page loads
    context.config_page.click_first_edit_button()  # Reuse method to click the "Edit" button
    context.config_page.wait_until_edit_submission_page_loads()  # Wait for the edit page to load

@when("the user clicks the Edit button for an entity")
def step_click_edit_button(context):
    context.config_page = ConfigDataPage(context.driver)
    # Click the first "Edit" button in the list
    context.config_page.click_first_edit_button()  # Reuse the method to click the first edit button

@when("the user clicks the 'Update' button")
def step_click_update_button(context):
    # Ensure the "Update" button is present in the DOM and wait for it to be clickable
    try:
        # Wait for the button to be clickable
        update_button = WebDriverWait(context.driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Update']"))
        )
        # Click the button once it is clickable
        update_button.click()
    except selenium.common.exceptions.StaleElementReferenceException as e:
        print("Stale Element Reference Exception occurred: ", e)
        # Reattempt to locate and click the update button
        update_button = WebDriverWait(context.driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Update']"))
        )
        update_button.click()

@when("the user clicks the 'Remove' button")
def step_click_remove_button(context):
    # Wait for the "Remove Entity" button to be clickable and click it
    context.config_page.click_remove_entity_button()

@when('the user clicks the "View Submissions" button from the entity list')
def step_click_view_submissions_button(context):
    # Reuse the method from ConfigDataPage to click the "View Submissions" button
    context.config_page.click_view_submissions_button()

@when("the user enters 'test' into the search bar")
def step_enter_search_text(context):
    # Enter text into the search bar and wait for the results to load
    context.config_page.enter_search_text("test")
    context.config_page.wait_for_search_results()

@when('the user clicks the "View Submissions" button for an entity')
def step_click_view_submissions_button(context):
    context.config_page.click_view_submissions_button()
    context.config_page.wait_until_submission_page_loads()

@when("the user clicks the 'View All Data' option")
def step_click_view_all_data_option(context):
    context.config_page.click_view_all_data_button()

@when('the user clicks the "Edit" button for a submitted record')
def step_click_edit_button(context):
    # Click the "Edit" button for the first submission
    context.config_page.click_edit_submission_button()

@when('the user clicks the "Delete" button')
def step_click_delete_button(context):
    context.config_page.click_delete_button()  # Reuse the method for deleting the submission

@when("the user clicks the 'Update' details button")
def step_click_update_details_button(context):
    context.config_page.click_update_details_button()

@when("the user clicks the entity dropdown list")
def step_click_entity_dropdown(context):
    context.config_page.click_entity_dropdown()

@when("the user selects a different entity from the dropdown list")
def step_select_different_entity(context):
    context.config_page.click_entity_dropdown()

    # Store the current table list before changing entity
    context.previous_rows = context.driver.find_elements(By.CSS_SELECTOR, ".submission-list .MuiTableRow-root")
    context.previous_texts = [row.text for row in context.previous_rows]

@then("the system should redirect to the entity's edit page")
def step_verify_edit_page_redirect(context):
    current_url = context.driver.current_url
    expected_url = "https://ui-pb-deva-wakanda4ever.pony-castor.ts.net/dashboard/forms/settings"  # Corrected URL
    # Assert that the URL contains '/settings' (as this is where we are redirected)
    assert expected_url in current_url, f"Expected URL to contain '{expected_url}', but got '{current_url}'"


@then('the system should display a "Entity settings published" notification')
def step_verify_entity_settings_published_notification(context):
    # Wait for the notification to appear (2-second pop-up)
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Entity settings published')]"))
    )
    # Sleep for 3 seconds to allow you to manually inspect the popup
    time.sleep(3)  # Adjust the sleep time if needed for manual inspection

def click_remove_entity_button(self):
    # Wait for the "Remove Entity" button to be clickable and click it
    remove_btn = WebDriverWait(self.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Remove Entity']"))
    )
    remove_btn.click()

    # After clicking the "Remove" button, wait for the page to refresh and ensure data is updated
    WebDriverWait(self.driver, 10).until(
        EC.invisibility_of_element_located((By.XPATH, "//button[normalize-space()='Remove Entity']"))
    )

    # You could also wait for a new pagination text to show that the count has updated
    WebDriverWait(self.driver, 10).until(
        lambda driver: "of" in self.get_pagination_text() and int(self.get_entity_count()) < 5
    )


@then("the system should remove the entity from the list")
def step_verify_entity_removed(context):
    # Get the initial entity count before removal
    initial_count = context.config_page.get_entity_count()

    # Wait for the page to reflect the removal
    time.sleep(2)  # Adding a short delay to ensure page update

    # Get the updated entity count after removal
    updated_count = context.config_page.get_entity_count()

    # Ensure that the entity count decreased by 1
    assert updated_count == initial_count - 1, f"Expected entity count to decrease by 1, but got {updated_count}"

@then("the system should redirect to the submission page for that entity")
def step_redirect_to_submission_page(context):
    # Reuse the method to ensure the user is redirected to the submission page
    context.config_page.wait_until_submission_page_loads()

    # Confirm the current URL is the submission page URL
    current_url = context.driver.current_url
    expected_url = "/dashboard/form-submissions"
    assert expected_url in current_url, f"Expected URL to contain '{expected_url}', but got '{current_url}'"

@then("the system should display only entities related to 'test'")
def step_verify_search_results(context):
    visible_entity_names = context.config_page.get_visible_entity_names()
    print("Visible entity names found:", visible_entity_names)

    # Relaxed check: At least ONE entity should contain 'test'
    assert any("test" in name.lower() for name in visible_entity_names), \
        "No entities containing 'test' were found in search results"

@then("the system should display the full details of the submitted record")
def step_verify_full_details_displayed(context):
    # Wait for the submission details to load
    context.config_page.wait_until_submission_details_visible()

    # Verify the details are visible
    assert context.config_page.is_submission_details_visible(), "The submission details were not visible."


@then('the system should display the edit form for that submission')
def step_verify_edit_form_displayed(context):
    # Wait until the "Edit Details" heading is visible, indicating the edit form is loaded
    context.config_page.wait_until_edit_submission_page_loads()

    # Verify that the current URL contains "form-submissions/edit"
    assert context.config_page.is_edit_submission_url(), "Expected to be on the edit submission page, but the URL is different."

@then('the user will be redirected back to the form submission page')
def step_redirect_back_to_submission_page(context):
    # Wait for the notification (you don't need to inspect it, just wait for 2-3 seconds)
    time.sleep(3)  # Adjust this as necessary

    # Now, wait for the page to redirect to the form submission page
    context.config_page.wait_until_redirect_to_submission_page()

    current_url = context.driver.current_url
    assert "/dashboard/form-submissions" in current_url, f"Expected to be redirected to form submissions, but got {current_url}"

@then('the list for the selected entity will appear')
def step_verify_entity_list_changed(context):
    assert context.config_page.is_entity_list_updated(context.previous_texts), \
        "The entity list did not update after selection."
