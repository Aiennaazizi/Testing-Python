Feature: Login functionality
  As a user
  I want to login to the application
  So that I can access the dashboard

  Scenario: Successful login with valid credentials
    Given the user is on the login page
    When the user enters a valid email and password
    And the user clicks the login button
    Then the user should be redirected to the dashboard

  Scenario: Login fails with empty username and password
    Given the user is on the login page
    When the user leaves both fields empty
    And the user clicks the login button with empty fields
    Then an error message “Email id is Required!” and “Password is Required” should be displayed

  Scenario: Login fails with incorrect email
    Given the user is on the login page
    When the user enters an incorrect email and a valid password
    And the user clicks the login button with incorrect email
    Then an error message "Request failed with status code 404" should be displayed

  Scenario: Login fails with invalid email format
    Given the user is on the login page
    When the user enters an improperly formatted email
    And the user clicks the login button with invalid email format
    Then a validation message "Not a valid email" should be displayed

  Scenario: Login fails with wrong password
    Given the user is on the login page
    When the user enters a valid email and an incorrect password
    And the user clicks the login button with wrong password
    Then a server error "Request failed with status code 500" should be displayed

  Scenario: Login fails when password is less than 8 characters
    Given the user is on the login page
    When the user enters a valid email and password that is less than 8 characters
    And the user clicks the login button with password less than 8 characters
    Then a validation message “Password must be at least 8 characters long” should be displayed
