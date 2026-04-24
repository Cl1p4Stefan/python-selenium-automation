from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ConfirmationPage:
    """
    Page Object for appointment confirmation screen
    """

    #Locators for confirmation page
    _CONFIRMATION_HEADER = (By.ID, "summary")
    _BTN_HOMEPAGE = (By.LINK_TEXT, "Go to Homepage")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout = 10)

    def get_header_text(self) -> str:
        # Extract the whole text from appointment summary
        return self.wait.until(
            EC.visibility_of_element_located(self._CONFIRMATION_HEADER)
        ).text
    
    def click_go_to_homepage(self):
        #End the flow and return to homepage
        self.wait.until(
            EC.element_to_be_clickable(self._BTN_HOMEPAGE)
        ).click()

        #Explicitly wait for the browser to go back to main page
        self.wait.until(
            EC.url_to_be("https://katalon-demo-cura.herokuapp.com/")
        )