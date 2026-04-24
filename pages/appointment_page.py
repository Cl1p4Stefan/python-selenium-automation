from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from pages.confirmation_page import ConfirmationPage
from selenium.webdriver.common.keys import Keys

class AppointmentPage:
    """
    Page Object for appointment page CURA Healthcare Medical
    It cover dropdown, checkbox, radio buttons, date input
    """

    URL = "https://katalon-demo-cura.herokuapp.com/profile.php#appointment"

    # Locators
    _SELECT_FACILITY = (By.ID, "combo_facility")
    _CHK_READMISSION = (By.ID, "chk_hospotal_readmission")
    _INPUT_DATE = (By.ID, "txt_visit_date")
    _TEXTAREA_COMMENT = (By.ID, "txt_comment")
    _BTN_BOOK = (By.ID, "btn-book-appointment")

    # XPath on @value for radio buttons
    # independent from text label which could be modified
    _RADIO_MEDICARE = (By.XPATH, "//input[@value='Medicare']")
    _RADIO_MEDICAID = (By.XPATH, "//input[@value='Medicaid']")
    _RADIO_NONE = (By.XPATH, "//input[@value='None']")

    # _CONFIRMATION_HEADER = (By.ID, "summary") - moved in ConfirmationPage

    # Map for selecting healthcare program by string
    _HEALTHCARE_PROGRAM_MAP = {
        "Medicare": _RADIO_MEDICARE,
        "Medicaid": _RADIO_MEDICAID,
        "None": _RADIO_NONE,
    }

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout=10)

    #methods, can be reused in the future

    def select_facility(self, facility_name: str) -> "AppointmentPage":
        """
        Select an option from native <select> dropdown
        Selenium's Select class handles scrolling and options internally
        We wait for the element to be present in the DOM before wrapping it.
        """
        element = self.wait.until(
            EC.presence_of_element_located(self._SELECT_FACILITY)
        )
        Select(element).select_by_visible_text(facility_name)
        return self
    
    def set_readmission(self, check: bool = True) -> "AppointmentPage":
        """
        Check or uncheck the readmission checkbox
        We check current state before click to avoid unwanted toggle
        if the method is called multiple times in the same test
        """
        checkbox = self.wait.until(
            EC.presence_of_element_located(self._CHK_READMISSION)
        )
        if checkbox.is_selected() != check:
            checkbox.click()
        return self

    def select_healthcare_program(self, program: str) -> "AppointmentPage":
        """
        Select healthcare program by radio button.
        'program' parameter accepts: 'Medicare', 'Medicaid', 'None'.
        Throw ValueError explicitly if value is invalid
        """
        #we use a list instead of multiple if/else for better scalability 
        #(if more options are added in the future)
        if program not in self._HEALTHCARE_PROGRAM_MAP:
            raise ValueError(
                f"Program '{program}' invalid. "
                f"Accepted values: {list(self._HEALTHCARE_PROGRAM_MAP.keys())}"
            )
        locator = self._HEALTHCARE_PROGRAM_MAP[program]
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        return self

    def enter_visit_date(self, date: str) -> "AppointmentPage":
        """
        Enter appointment date in the date input field.
        We send the date as a string in the expected format 'DD/MM/YYYY'.
        We use send_keys directly on the input field, 
        which is more reliable than interacting with the calendar widget.
        """
        date_input = self.wait.until(
            EC.element_to_be_clickable(self._INPUT_DATE)
        )
        date_input.clear()
        date_input.send_keys(date)
        date_input.send_keys(Keys.TAB) #close the calendar
        return self

    def enter_comment(self, comment: str) -> "AppointmentPage":
        "Comments section"
        textarea = self.wait.until(
            EC.visibility_of_element_located(self._TEXTAREA_COMMENT)
        )
        textarea.clear()
        textarea.send_keys(comment)
        return self

    def click_book_appointment(self) -> "AppointmentPage":
        "Book appointment button"
        self.wait.until(
            EC.element_to_be_clickable(self._BTN_BOOK)
        ).click()
        return self


    #convenience method: the complete flux in a single call

    def book_appointment(
        self,
        facility: str,
        readmission: bool,
        program: str,
        date: str,
        comment: str,
    ) -> ConfirmationPage:
        """
        Execute complete booking flow
        After final click, return ConfirmationPage object
        which represents the transition to the new page
        """

        self.select_facility(facility)\
            .set_readmission(readmission)\
            .select_healthcare_program(program)\
            .enter_visit_date(date)\
            .enter_comment(comment)\
            .click_book_appointment()
        
        return ConfirmationPage(self.driver) #transition between pages