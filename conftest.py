import pytest
from pages.login_page import LoginPage
from utils.driver_factory import get_driver

VALID_USERNAME = "John Doe"
VALID_PASSWORD = "ThisIsNotAPassword"

@pytest.fixture(scope="function")
def driver():
    """
    Fixture which turns on the browser before each test
    and it closes it afterwards, no matter the result
    """
    web_driver = get_driver("chrome")
    web_driver.implicitly_wait(0) # Explicit waits ONLY, no mix with implicit
    yield web_driver
    web_driver.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """
    Composed fixture: it receives 'driver' turned on, executes login
    and returns the authenticated driver.

    The appointment tests do not know how the login works
    If login flow changes, we make changes only here
    """
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    login_page = LoginPage(driver)
    login_page.open().login(VALID_USERNAME, VALID_PASSWORD)

    #we wait for the confirmation of login before the test takes control
    WebDriverWait(driver, 10).until(EC.url_contains("appointment"))

    yield driver