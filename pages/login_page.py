from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    """
    Page Object for authentication page CURA Healthcare
    """
    
    URL = "https://katalon-demo-cura.herokuapp.com/"
    
    # Locators
    _BTN_MENU = (By.ID, "btn-make-appointment")
    _INPUT_USERNAME = (By.ID, "txt-username")
    _INPUT_PASSWORD = (By.ID, "txt-password")
    _BTN_LOGIN = (By.ID, "btn-login")

    #XPath used here because element has no ID/own name
    _ERROR_MESSAGE = (By.XPATH, "//p[@class='lead text-danger']")

    def __init__(self, driver):
        self.driver = driver
        # Standard timeout for all explicit waits in this page
        self.wait = WebDriverWait(driver, timeout=10)

    def open(self) -> "LoginPage":
        """
        Navigate to the URL of the app. Return self for method chaining
        """
        self.driver.get(self.URL)
        return self
    
    def click_menu(self) -> "LoginPage":
        """
        Press menu button which reveals the login form.
        EC.element_to_be_clickable guarantees that the element is visible and
        interactable before click
        """
        self.wait.until(EC.element_to_be_clickable(self._BTN_MENU)).click()
        return self
    
    def enter_username(self, username: str) -> "LoginPage":
        element = self.wait.until(EC.visibility_of_element_located(self._INPUT_USERNAME))
        element.clear()
        element.send_keys(username)
        return self
    
    def enter_password(self, password: str) -> "LoginPage":
        element = self.wait.until(EC.visibility_of_element_located(self._INPUT_PASSWORD))
        element.clear()
        element.send_keys(password)
        return self
    
    def click_login(self) -> "LoginPage":
        self.wait.until(EC.element_to_be_clickable(self._BTN_LOGIN)).click()
        return self
    
    def login(self, username: str, password: str) -> "LoginPage":
        """
        Convenience method which executes the complete login flow
        It uses method chaining
        """
        return (
            self.click_menu()
                .enter_username(username)
                .enter_password(password)
                .click_login()
        )
    
    def get_error_message(self) -> str:
        # Returns the text of error messages (for negative tests)
        return self.wait.until(
            EC.visibility_of_element_located(self._ERROR_MESSAGE)
        ).text