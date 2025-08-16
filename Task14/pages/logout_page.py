# pages/logout_page.py
from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class LogoutPage(BasePage):
    PROFILE_NAME = (By.XPATH, "//p[@class='avatar-profile-name d-flex fs-normal m-0']")
    LOGOUT_BUTTON = (By.XPATH, "//div[text()='Log out']")

    def logout(self):
        # Click on profile first (to expand the dropdown)
        self.click_element(self.PROFILE_NAME)

        # Then click on Log out
        self.click_element(self.LOGOUT_BUTTON)

        # After logout, you should be redirected back to login
        return True
