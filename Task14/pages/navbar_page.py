from selenium.webdriver.common.by import By
from .base_page import BasePage

class NavBar(BasePage):
    PROFILE_NAME = (By.XPATH, "//p[contains(@class,'avatar-profile-name')]")
    LOGOUT = (By.XPATH, "//div[@class='user-avatar-menu' and normalize-space()='Log out']")

    def is_logged_in(self) -> bool:
        return self.exists(self.PROFILE_NAME, timeout=8)

    def open_profile_menu(self):
        # Usually clicking the profile name reveals the menu
        self.click_safely(self.PROFILE_NAME); return self

    def logout(self):
        if not self.exists(self.LOGOUT, timeout=2):
            self.open_profile_menu()
        self.click_safely(self.LOGOUT); return self
