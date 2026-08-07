Feature: Personal Expense Tracker - Core Functionalities

  Background:
    Given the Expense Tracker application is running

  @smoke @navigation
  Scenario: Navigate to Add Purchase page from Home
    When I open the Home page
    And I click the "Add Purchase" navigation link
    Then I should see the "Add a Purchase" heading

  @smoke @purchase
  Scenario: Add a purchase successfully with required fields only
    When I open the Add Purchase page
    And I submit a new purchase with:
      | date     | 2026-08-01 |
      | business | Coffee Shop |
      | amount   | 4.50 |
      | category | Restaurants |
      | description | |
    Then I should see a success message for adding a purchase

  @negative @validation
  Scenario: Adding a purchase fails when required fields are missing
    When I open the Add Purchase page
    And I submit a new purchase with:
      | date     | 2026-08-01 |
      | business |  |
      | amount   | 10 |
      | category | Groceries |
      | description | Missing business |
    Then I should see an error message for adding a purchase

  @purchase @category
  Scenario: Add a purchase with category 'Other' and custom category
    When I open the Add Purchase page
    And I select category "Other"
    And I enter custom category "Pet Supplies"
    And I submit a new purchase with:
      | date     | 2026-08-02 |
      | business | Pet Store |
      | amount   | 32.10 |
      | category | Other |
      | description | Cat food |
    Then I should see a success message for adding a purchase

  @data @recent
  Scenario: Recent Purchases table displays rows after a purchase is added
    Given at least one purchase exists
    When I open the Recent Purchases page
    Then I should see at least 1 row in the purchases table

  @api @data
  Scenario: Overview data endpoint returns monthly totals
    When I request GET "/overview-data"
    Then the response status should be 200
    And the response should be a JSON array

  @api @data
  Scenario: Month data endpoint supports filtering by month and limit
    When I request GET "/month-data?month=2026-08&limit=10"
    Then the response status should be 200
    And the response should be a JSON array
