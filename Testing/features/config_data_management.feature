Feature: Configuration Data Management
  As a system administrator
  I want to manage configuration entities
  So that users can interact with properly configured forms

  Background:
    Given the user is logged in and on the Configuration Data page

  Scenario: Edit an existing entity from the list
    Given there is a list of entities displayed
    When the user clicks the Edit button for an entity
    Then the system should redirect to the entity's edit page

  Scenario: Update an existing form
    Given the user is on the edit page of a published entity
    When the user clicks the 'Update' button
    Then the system should display a "Entity settings published" notification

  Scenario: Remove a published entity
    Given there is a list of entities displayed
    And the user is on the edit page of a published entity
    When the user clicks the 'Remove' button
    Then the system should remove the entity from the list

  Scenario: View submissions for an entity
    Given there is a list of entities displayed
    When the user clicks the "View Submissions" button from the entity list
    Then the system should redirect to the submission page for that entity

  Scenario: Search for entities using the search bar
    Given there is a list of entities displayed
    When the user enters 'test' into the search bar
    Then the system should display only entities related to 'test'

  Scenario: View submission details
    When the user clicks the "View Submissions" button for an entity
    And the user clicks the 'View All Data' option
    Then the system should display the full details of the submitted record

  Scenario: View edit details
    When the user clicks the "View Submissions" button for an entity
    And the user clicks the "Edit" button for a submitted record
    Then the system should display the edit form for that submission

  Scenario: Delete entity in edit details
    Given the user is on the edit details form submission page
    When the user clicks the "Delete" button
    Then the user will be redirected back to the form submission page

  Scenario: Update entity in edit details
    Given the user is on the edit details form submission page
    When the user clicks the 'Update' details button
    Then the user will be redirected back to the form submission page

  Scenario: Select a different Entity
    When the user clicks the "View Submissions" button for an entity
    When the user clicks the entity dropdown list
    And the user selects a different entity from the dropdown list
    Then the list for the selected entity will appear
