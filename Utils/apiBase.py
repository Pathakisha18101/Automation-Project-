'''from playwright.sync_api import Playwright

order_payload = {
    "orders": [
        {"country": "India", "productOrderedId": "68a961459320a140fe1ca57a"}
    ]
}

class APIUtils:
    def getToken(self, playwright: Playwright, user_credentials):
        userEmail = user_credentials["userEmail"]
        userPassword = user_credentials["userPassword"]
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(
            "api/ecom/auth/login",
            data={"userEmail": userEmail, "userPassword": userPassword}
        )
        assert response.ok, f"❌ Login failed: {response.text()}"
        response_body = response.json()
        print(response_body)
        return response_body["token"]

    def createOrder(self , playwright: Playwright , user_credentials):
        token = self.getToken(playwright, user_credentials)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(
            "api/ecom/order/create-order",
            data=order_payload,
            headers={
                "authorization": token,
                "content-type": "application/json"
            }
        )
        assert response.ok, f"❌ Order creation failed: {response.text()}"
        response_body = response.json()
        order_id = response_body["orders"][0]
        print(f"✅ Order Created: {order_id}")
        return order_id

'''

from playwright.sync_api import Playwright
import json

class APIUtils:


    def getToken(self, playwright, user_credentials):
        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com"
        )

        response = api_request_context.post(
            "/api/ecom/auth/login",
            data=json.dumps(user_credentials),
            headers={
                "Content-Type": "application/json"
            },
            timeout=60000
        )

        response_json = response.json()
        token = response_json["token"]

        return token

    def getProductId(self, playwright: Playwright, token):

        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com",
            extra_http_headers={"authorization": token}
        )

        # ✅ IMPORTANT: This API is POST not GET
        response = api_request_context.post("api/ecom/product/get-all-products")

        assert response.ok, f"Product fetch failed: {response.text()}"

        products = response.json()["data"]

        # Pick first product
        product_id = products[0]["_id"]

        return product_id


    def createOrder(self, playwright: Playwright, user_credentials):

        token = self.getToken(playwright, user_credentials)

        product_id = self.getProductId(playwright, token)

        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com"
        )

        order_payload = {
            "orders": [
                {
                    "country": "India",
                    "productOrderedId": product_id
                }
            ]
        }

        response = api_request_context.post(
            "api/ecom/order/create-order",
            data=order_payload,
            headers={"authorization": token}
        )

        assert response.ok, f"Order creation failed: {response.text()}"

        return response.json()["orders"][0]