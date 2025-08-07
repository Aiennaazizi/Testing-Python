import re

from selenium.common import TimeoutException, StaleElementReferenceException, ElementClickInterceptedException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
import time

class ConfigDataPage(BasePage):
    def open_explore_forms(self):
        self.click(By.XPATH, "//button[normalize-space()='Explore Forms']")

    def wait_until_page_loaded(self):
        """Wait for config page to load"""
        self.wait_until_title_contains("Configuration Data")

    def click_first_edit_button(self):
        self.wait_for_element(By.XPATH, "//button[normalize-space()='Edit']")
        self.click(By.XPATH, "(//button[normalize-space()='Edit'])[1]")  # Click the first Edit button

        # Debugging: Print the current URL after clicking "Edit"
        print("Current URL after clicking Edit:", self.driver.current_url)

    def confirm_edit_form_loaded(self):
        self.wait_for_element(By.TAG_NAME, "form")

    def click_create_entity_button(self):
        self.click(By.XPATH, "//button[normalize-space()='Create Entity']")

    def get_entity_name_validation_error(self):
        return self.driver.find_element(By.ID, "formLabel").get_attribute("validationMessage")

    def get_entity_description_validation_error(self):
        return self.driver.find_element(By.ID, "formDescription").get_attribute("validationMessage")

    def click_create_new_entity_button(self):
        self.click(By.XPATH, "//button[normalize-space()='Create New Entity']")

    def click_remove_entity_button(self):
        # Wait for the "Remove Entity" button to be clickable and click it
        remove_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(text(), 'Remove Entity')]")
            )
        )
        remove_btn.click()

    def wait_until_back_on_entity_list(self):
        self.wait.until(EC.presence_of_element_located((By.XPATH, "//button[normalize-space()='Create New Entity']")))

    def get_pagination_text(self):
        return self.get_text(By.CSS_SELECTOR, "p.MuiTablePagination-displayedRows")

    def get_entity_count(self):
        text = self.get_pagination_text()
        print("Pagination text found:", text)  # Optional debug
        match = re.search(r"of\s+(\d+)", text)
        entity_count = int(match.group(1)) if match else 0
        print(f"Entity count after removal: {entity_count}")
        return entity_count

    def click_view_submissions_button(self):
        self.wait_for_element(By.XPATH, "(//button[normalize-space()='View Submissions'])[1]")
        self.click(By.XPATH, "(//button[normalize-space()='View Submissions'])[1]")

    def wait_until_submission_page_loads(self):
        self.wait.until(EC.url_contains("/dashboard/form-submissions"))

    def enter_search_text(self, text):
        search_input = self.driver.find_element(By.CSS_SELECTOR, "input[placeholder='Search…']")
        search_input.clear()
        search_input.send_keys(text)
        # Sometimes needed to trigger search
        search_input.send_keys(Keys.RETURN)
        time.sleep(1)  # brief delay for search to complete

    def wait_for_search_results(self):
        self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "[data-field='formLabel'] .MuiTypography-body1")
            )
        )

    def get_visible_entity_names(self):
        # Find only the visible entity name elements
        visible_elements = self.driver.find_elements(
            By.CSS_SELECTOR,
            "div.MuiTypography-root.MuiTypography-body1.css-dvqrjo"
        )

        # Extract the text from these elements
        visible_entity_names = [el.text.strip() for el in visible_elements if el.is_displayed() and el.text.strip()]

        # Debugging: Print the visible entity names
        print("Visible entity names:", visible_entity_names)

        return visible_entity_names

    def click_view_all_data_button(self):
        button = self.wait_for_element(By.XPATH, "//button[normalize-space()='View all Data']")
        button.click()

    def wait_until_submission_details_visible(self):
        self.wait_for_element(By.XPATH, "//h4[normalize-space()='Details']")

    def is_submission_details_visible(self):
        try:
            self.driver.find_element(By.XPATH, "//h4[normalize-space()='Details']")
            return True
        except:
            return False

    def click_edit_submission_button(self):
        # Click the first visible "Edit" button in the submission list
        edit_btn = self.wait_for_element(By.XPATH,"//button[contains(@class, 'edit-btn') and normalize-space()='Edit']")
        edit_btn.click()

    def wait_until_edit_submission_page_loads(self):
        self.wait_for_element(By.XPATH, "//h4[normalize-space()='Edit Details']")

    def is_edit_submission_url(self):
        return "form-submissions/edit" in self.driver.current_url

    def click_delete_button(self):
        # Wait for the button to be clickable
        delete_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Delete']"))
        )

        # Sleep for a brief moment before clicking
        time.sleep(1)

        # Click the delete button
        delete_btn.click()

    def wait_until_redirect_to_submission_page(self):
        # Wait for the user to be redirected back to the form submission page
        WebDriverWait(self.driver, 10).until(
            EC.url_contains("/dashboard/form-submissions")
        )

    def click_update_details_button(self):
        # Wait for the Edit Details heading to be visible (unique to this page)
        self.wait_for_element(By.XPATH, "//h4[normalize-space()='Edit Details']")
        # Now click the update button specifically for this page
        self.click(By.XPATH,
                   "//button[contains(@class, 'MuiButton-containedSecondary') and normalize-space()='Update']")

    def click_entity_dropdown(self, retries=3):
        for attempt in range(retries):
            try:
                dropdown = WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.ID, "simple-form-select"))
                )
                WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.ID, "simple-form-select"))
                )
                dropdown.click()
                return  # ✅ success, exit function
            except (StaleElementReferenceException, ElementClickInterceptedException) as e:
                if attempt < retries - 1:
                    print(f"Retrying click on dropdown due to: {e.__class__.__name__}")
                    time.sleep(1)  # wait and try again
                    continue
                else:
                    raise  # Exhausted all retries

    def select_any_different_entity(self):
        time.sleep(0.5)  # Allow dropdown to open

        # Get the currently selected entity text (e.g., "Remove", "Test9", etc.)
        current_selected = self.driver.find_element(By.ID, "simple-form-select").text.strip()
        print(f"Currently selected: '{current_selected}'")

        # Find all options in the dropdown
        options = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.XPATH, "//li[contains(@class, 'MuiMenuItem-root')]"))
        )

        print(f"Found {len(options)} options in dropdown.")

        for option in options:
            option_text = option.text.strip()

            # Skip placeholder like "Select Entity"
            if option_text in ["Select Entity", ""] or option_text == current_selected:
                continue

            print(f"Selecting different entity: '{option_text}'")
            option.click()
            return

        raise Exception("No different entity found to select.")

    def is_entity_list_updated(self):
        try:
            updated_list = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".submission-list"))  # Adjust if needed
            )
            return updated_list.is_displayed()
        except TimeoutException:
            return False







