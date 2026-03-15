Feature: Order Transaction
  Tests related to Order Transactions

  Scenario Outline: Verify Order success message shown in details page
    Given place the item order with "<userEmail>" and "<password>"
    And the user is on landing page
    When I login to portal with "<userEmail>" and "<password>"
    And navigate to order page
    And select the orderid
    Then order message is successfully displayed

    Examples:
      | userEmail              | password     |
      | rahulshetty@gmail.com  | Iamking@000  |
      | anshika@gmail.com      | Iamking@000  |


# if we want some data to pass then mark that scenario as Scenario Outline