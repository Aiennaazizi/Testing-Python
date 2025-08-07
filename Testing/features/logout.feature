Feature: Logout

  Scenario: User logs out successfully
    Given the user logged in as a valid user
    When the user click the "Logout" button
    Then the user should be redirected to the homepage