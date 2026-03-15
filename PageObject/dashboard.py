from PageObject.ordersHistory import orderHistoryPage


class Dashboard:
    def __init__(self,page):
        self.page = page

    def OrderNavigationLink(self):
        self.page.get_by_role("button", name="ORDERS").click()
        orderhistorypage = orderHistoryPage(self.page)
        return orderhistorypage
