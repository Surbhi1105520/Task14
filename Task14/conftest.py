import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://v2.zenclass.in"

def build_driver(policy="allow", origin=BASE_URL):
    opts = Options()
    opts.add_argument("--start-maximized")
    # Block or allow native push notifications
    if policy == "block":
        opts.add_experimental_option("prefs", {"profile.default_content_setting_values.notifications": 2})
    drv = webdriver.Chrome(options=opts)
    if policy == "allow":
        drv.execute_cdp_cmd("Browser.grantPermissions", {"origin": origin, "permissions": ["notifications"]})
    return drv

@pytest.fixture
def driver():
    d = build_driver(policy="allow")
    yield d
    d.quit()

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL
