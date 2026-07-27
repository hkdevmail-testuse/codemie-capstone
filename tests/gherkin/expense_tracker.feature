Feature: Personal Expense Tracker
  As a user
  I want to add purchases and view analytics
  So that I can track spending over time

  Background:
    Given the Expense Tracker application is running

  @smoke @ui
  Scenario: Navigate using header menu
    When I open the Home page
    Then I should see the navigation links
      | link             |
      | Home             |
      | Add Purchase     |
      | Monthly Overview |
      | View Recent      |

  @smoke @ui
  Scenario: Add a purchase with required fields (no receipt)
    Given I open the Add Purchase page
    When I submit a purchase with
      | date       | business   | amount | category   | description |
      | 2026-07-01 | Test Store | 12.34  | Groceries  | apples      |
    Then I should see the status message "Purchase added successfully!"

  @ui
  Scenario: Add a purchase with custom category (Other)
    Given I open the Add Purchase page
    When I select category "Other"
    Then the custom category field should be visible and required
    When I submit a purchase with custom category
      | date       | business    | amount | customCategory | description |
      | 2026-07-02 | Custom Shop | 5.00   | Hobby          | model kit   |
    Then I should see the status message "Purchase added successfully!"

  @api
  Scenario: Add purchase API validates missing required fields
    When I POST "/add" with form fields
      | date       | business | amount | category |
      | 2026-07-03 |         | 10.00  | Misc     |
    Then the response status should be 400
    And the response json should contain "Missing required fields"

  @api
  Scenario: Add purchase API validates invalid date format
    When I POST "/add" with form fields
      | date       | business | amount | category |
      | 07/03/2026 | Store    | 10.00  | Misc     |
    Then the response status should be 400
    And the response json should contain "Invalid date format"

  @api
  Scenario: Add purchase API validates invalid amount (negative)
    When I POST "/add" with form fields
      | date       | business | amount | category |
      | 2026-07-03 | Store    | -1     | Misc     |
    Then the response status should be 400
    And the response json should contain "Invalid amount"

  @api
  Scenario: Month data returns purchases with enforced limit
    When I GET "/month-data?limit=1"
    Then the response status should be 200
    And the response json should be an array
    And the response json array length should be <= 1

  @api
  Scenario: Month data filters by month
    Given I have at least one purchase in month "2026-07"
    When I GET "/month-data?month=2026-07&limit=50"
    Then the response status should be 200
    And each returned purchase should have month "2026-07"

  @api
  Scenario: Overview data returns monthly totals sorted ascending
    When I GET "/overview-data?sort=ASC"
    Then the response status should be 200
    And the response json should be an array
    And the response months should be sorted ascending

  @api
  Scenario: Monthly category data can be fetched for a specific month
    Given I have at least one purchase in month "2026-07"
    When I GET "/monthly-category-data?month=2026-07"
    Then the response status should be 200
    And the response json should be an array
