from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Flexible XPaths for email/password/login on ZenClass
    EMAIL_INPUT = (By.XPATH, "//input[@type='text']")
    
    PASSWORD_INPUT = (By.XPATH,"//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH,"//button[@type='submit']")

    # Post-login anchor: profile name <p class="avatar-profile-name ...">Name</p>
    PROFILE_NAME = (By.XPATH,"//div[@class='user-name-div']")

    ERROR_TOAST = (By.XPATH,"//*[contains(@class,'toast') ]")

    def load(self, base_url: str):
        return self.open(base_url)

    def fill_username(self, username: str):
        self.type(self.EMAIL_INPUT, username); return self

    def fill_password(self, password: str):
        self.type(self.PASSWORD_INPUT, password); return self

    def submit(self):
        self.click_safely(self.LOGIN_BUTTON); return self

    def login(self, username: str, password: str):
        self.fill_username(username).fill_password(password).submit()
        return self

    # validations
    def username_ready(self) -> bool:
        return self.exists(self.EMAIL_INPUT, timeout=6)

    def password_ready(self) -> bool:
        return self.exists(self.PASSWORD_INPUT, timeout=6)

    def submit_clickable(self) -> bool:
        try:
            self.wait_clickable(self.LOGIN_BUTTON); return True
        except Exception:
            return False

    def success_visible(self) -> bool:
        return self.exists(self.PROFILE_NAME, timeout=10)

    def error_visible(self) -> bool:
        return self.exists(self.ERROR_TOAST, timeout=6)
    
    