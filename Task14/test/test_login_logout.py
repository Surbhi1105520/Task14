import os
import pytest
from pages.login_page import LoginPage
from pages.navbar_page import NavBar

VALID_EMAIL = os.environ.get("ZEN_EMAIL", "surbhi1105520@gmail.com")
VALID_PASS  = os.environ.get("ZEN_PASS",  "Avnisingh@2575")

INVALID_EMAIL = "wrong@example.com"
INVALID_PASS  = "wrongpass123"

@pytest.mark.parametrize("locator_name", ["EMAIL_INPUT", "PASSWORD_INPUT"])
def test_inputs_visible(driver, base_url, locator_name):
    lp = LoginPage(driver).load(base_url)
    assert getattr(lp, "username_ready" if locator_name=="EMAIL_INPUT" else "password_ready")(), \
        f"{locator_name} not visible/enabled"

def test_submit_button_clickable(driver, base_url):
    lp = LoginPage(driver).load(base_url)
    assert lp.submit_clickable(), "Submit/Login button is not clickable"

@pytest.mark.positive
def test_successful_login_then_logout(driver, base_url):
    lp = LoginPage(driver).load(base_url).login(VALID_EMAIL, VALID_PASS)
    assert lp.success_visible(), "Login did not succeed (profile not visible)"
    nav = NavBar(driver)
    assert nav.is_logged_in(), "Profile name not visible after login"
    nav.logout()
    # back to login page: email input visible or URL indicates login
    assert lp.username_ready() or lp.url_contains("login"), "After logout, not back at login"

@pytest.mark.negative
def test_unsuccessful_login_shows_error(driver, base_url):
    lp = LoginPage(driver).load(base_url).login(INVALID_EMAIL, INVALID_PASS)
    # Either explicit error toast shows OR profile does NOT appear
    assert lp.error_visible() or not lp.success_visible(), "Expected error feedback for invalid login"
