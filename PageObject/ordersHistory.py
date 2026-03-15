from playwright.async_api import expect
from PageObject.orderDetail import orderDetail


class orderHistoryPage:

    def __init__(self, page):
        self.page = page

    def SelectOrder(self,order_id):
        row = self.page.locator("tr").filter(has_text=order_id)
        row.get_by_role("button", name="View").click()
        orderDetailPage = orderDetail(self.page)
        return orderDetailPage