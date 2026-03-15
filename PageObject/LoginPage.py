
from PageObject.dashboard import Dashboard

class LoginPage:
    def __init__(self, page):
        self.page = page

    def navigate(self):
        # 🧭 Open the Login Page URL
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self, userEmail, userPassword):
        self.page.get_by_placeholder("email@example.com").fill(userEmail)
        self.page.get_by_placeholder("enter your passsword").fill(userPassword)
        self.page.get_by_role("button", name="Login").click()

        from PageObject.dashboard import Dashboard
        return Dashboard(self.page)
