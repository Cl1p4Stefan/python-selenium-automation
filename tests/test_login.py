import pytest
from pages.login_page import LoginPage

# Credentials defined as constants 
# usually they would come from environmental variables or .env file 

VALID_USERNAME = "John Doe"
VALID_PASSWORD = "ThisIsNotAPassword"

class TestLogin:
    """
    Tests for authentication to CURA Healthcare
    """
    
    @pytest.mark.smoke
    def test_login_with_valid_credentials(self, driver):
        """
        Positive scenario: user successfully logins
        
        After login, URL contains '/appointment' - 
        We check navigation
        """
        login_page = LoginPage(driver)
        
        login_page.open().login(VALID_USERNAME, VALID_PASSWORD)

        # Explicit wait on URL change
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        WebDriverWait(driver, 10).until(EC.url_contains("appointment"))

        assert "appointment" in driver.current_url, (
            f"Login esuat. URL curent: {driver.current_url}"
        )

    @pytest.mark.regression
    def test_login_with_wrong_password(self, driver):
        """
        Negative scenario: incorrect password shows error message
        Assertion: we check the exact text of the message. If the text is changed
        in application, the tests warns us
        """
        login_page = LoginPage(driver)
        login_page.open().login(VALID_USERNAME, "WrongPassword123!")

        error_text = login_page.get_error_message()

        assert error_text == "Login failed! Please ensure the username and password are valid.", (
            f"Unexpected error message: '{error_text}'"
        )

    @pytest.mark.regression
    def test_login_with_empty_credentials(self, driver):
        """
        Negative scenario: empty fields - same error message as wrong password
        We check that the app doesn't crash or doesn't throw an unexpected error
        """
        login_page = LoginPage(driver)

        login_page.open().login("", "")

        error_text = login_page.get_error_message()

        assert error_text == "Login failed! Please ensure the username and password are valid.", (
            f"Unexpected error message: '{error_text}'"
        )