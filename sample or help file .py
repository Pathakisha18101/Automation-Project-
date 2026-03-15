import json
import os
import pytest
from playwright.sync_api import Playwright, expect
from Framework.Utils.apiBase import APIUtils
from Framework.PageObject.LoginPage import LoginPage


# ✅ Correct file path (Data folder is inside Framework)
base_dir = os.path.dirname(__file__)  # current folder = Framework
file_path = os.path.join(base_dir, 'Data', 'credential.json')

print("📁 JSON file path:", file_path)
print("📂 File exists?", os.path.exists(file_path))

# ✅ Load JSON data
with open(file_path, 'r', encoding='utf-8') as f:
    test_data = json.load(f)
    print(test_data)
    users_credential_list = test_data['user_credentials']


@pytest.mark.parametrize('user_credentials', users_credential_list)
def test_e2e_web_api(playwright: Playwright, user_credentials):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    api_test = APIUtils()
    order_id = api_test.createOrder(playwright, user_credentials)

    login_page = LoginPage(page)
    login_page.navigate()
    dashboard_page = login_page.login(user_credentials["userEmail"], user_credentials["userPassword"])
    order_history_page = dashboard_page.OrderNavigationLink()
    order_detail_page = order_history_page.SelectOrder(order_id)
    order_detail_page.verifyOrderMessage()

    context.close()
    browser.close()



'''import json
import os
import pytest

from playwright.sync_api import Playwright
from API.Utils.apiBase import APIUtils
from Framework.PageObject.LoginPage import LoginPage

base_dir = os.path.dirname(__file__)
file_path = os.path.join(base_dir, 'Data', 'credential.json')

with open(file_path, 'r', encoding='utf-8') as f:
    test_data = json.load(f)
    users_credential_list = test_data['user_credentials']

@pytest.mark.parametrize('user_credentials', users_credential_list)
def test_e2e_web_api(playwright: Playwright, user_credentials):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    api_test = APIUtils()
    order_id = api_test.createOrder(playwright, user_credentials)

    login_page = LoginPage(page)
    login_page.navigate()
    dashboard_page = login_page.login(user_credentials["userEmail"], user_credentials["userPassword"])
    order_history_page = dashboard_page.OrderNavigationLink()
    order_detail_page = order_history_page.SelectOrder(order_id)
    order_detail_page.verifyOrderMessage()

    context.close()
    browser.close()
'''