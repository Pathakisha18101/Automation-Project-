import pytest
from pytest_bdd import given, when, then, scenarios
from pytest_bdd.parsers import parse

'''from BDD_framework.PageObject.LoginPage import LoginPage
from BDD_framework.Utils.apiBase import APIUtils
from BDD_framework.conftest import browserInstance'''

from PageObject.LoginPage import LoginPage
from Utils.apiBase import APIUtils


# 👇 Load Feature File
scenarios('features/OrderTransaction.feature')


# Shared Data Fixture
@pytest.fixture
def shared_data():
    return {}


# =============== GIVEN STEPS =============== #

@given(parse('place the item order with "{userEmail}" and "{password}"'))
def place_item_order(playwright, userEmail, password, shared_data):
    user_credentials = {
        "userEmail": userEmail,
        "userPassword": password
    }
    api_test = APIUtils()
    order_id = api_test.createOrder(playwright, user_credentials)
    shared_data["orderid"] = order_id


@given("the user is on landing page")
def user_on_landing_page(browserInstance, shared_data):
    login_page = LoginPage(browserInstance)
    #login_page.navigate()
    shared_data["loginpage"] = login_page


# =============== WHEN STEPS =============== #

@when(parse('I login to portal with "{userEmail}" and "{password}"'))
def login_to_portal(userEmail, password, shared_data):
    login_page = shared_data["loginpage"]
    dashboard_page = login_page.login(userEmail, password)
    shared_data["dashboard"] = dashboard_page


@when("navigate to order page")
def navigate_to_orders_pages(shared_data):
    dashboard_page = shared_data["dashboard"]
    order_history_page = dashboard_page.OrderNavigationLink()
    shared_data["orderhistorypage"] = order_history_page


@when("select the orderid")
def select_order_id(shared_data):
    order_history_page = shared_data["orderhistorypage"]
    order_id = shared_data["orderid"]
    order_detail_page = order_history_page.SelectOrder(order_id)
    shared_data["orderdetailpage"] = order_detail_page


# =============== THEN STEP =============== #

@then("order message is successfully displayed")
def order_message_success(shared_data):
    order_detail_page = shared_data["orderdetailpage"]
    order_detail_page.verifyOrderMessage()
