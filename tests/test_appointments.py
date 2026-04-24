import pytest
from pages.appointment_page import AppointmentPage 

# Externalized test data separated from test logic
# usually, they would come from a JSON/CSV file

APPOINTMENT_SCENARIOS = [
    pytest.param(
        {
            "facility": "Hongkong CURA Healthcare Center",
            "readmission": True,
            "program": "Medicare",
            "date": "27/04/2025",
            "comment": "Automated test - scenario Medicare with readmission"
        },
        id="medicare_with_readmission", # clear ID in test report
    ),
    pytest.param(
        {
            "facility": "Seoul CURA Healthcare Center",
            "readmission": False,
            "program": "Medicaid",
            "date": "28/02/2024",
            "comment": "Automated test - scenario Medicaid no readmission"
        },
        id="medicaid_no_readmission", 
    ),
    pytest.param(
        {
            "facility": "Tokyo CURA Healthcare Center",
            "readmission": False,
            "program": "None",
            "date": "01/06/1999",
            "comment": "Automated test - scenario None program"
        },
        id="no_program_no_readmission", 
    ),
]


class TestAppointment:
    """
    E2E suite for complete flow: 
    
    authentication -> appointment -> confirmation

    We use 'logged_in_driver' fixture because the login is a precondition,
    not the purpose of the test
    """

    @pytest.mark.smoke
    @pytest.mark.parametrize("scenario", APPOINTMENT_SCENARIOS)
    def test_book_appointment_success(self, logged_in_driver, scenario):
        """
        Checks the complete booking flow for multiple data scenarios

        Assertion: 'Appointment Confirmation' is the header of the confirmation page,
        proving the app processed the request successfully e2e
        """
        appointment_page = AppointmentPage(logged_in_driver)
        #1. We complete the form and save the confirmation page returned 
        confirmation_page = appointment_page.book_appointment(
            facility = scenario["facility"],
            readmission = scenario["readmission"],
            program = scenario["program"],
            date=scenario["date"],
            comment = scenario["comment"],
        )

        #2. Extract the text from the new page
        confirmation_text = confirmation_page.get_header_text()

        assert "Appointment Confirmation" in confirmation_text, (
            f"Booking esuat pentru scenariul '{scenario}'. "
        )

        #3. End the flow by pressing the 'Go to homepage' button
        confirmation_page.click_go_to_homepage()

    @pytest.mark.regression
    def test_book_appointment_confirms_facility(self, logged_in_driver):
        """
        Data integrity check test: we check that the selected facility
        appears correctly in the confirmation page

        to prevent 'data is saved but it is incorrectly displayed' types of bugs
        """
        appointment_page = AppointmentPage(logged_in_driver)

        selected_facility = "Hongkong CURA Healthcare Center"

        confirmation_page = appointment_page.book_appointment(
            facility = selected_facility,
            readmission=False,
            program="None",
            date="10/07/2025",
            comment="Data integrity check for facility field",
        )

        #2. Extragem textul de pe noua pagina
        confirmation_text = confirmation_page.get_header_text()

        assert "Appointment Confirmation" in confirmation_text, (
            "Pagina de confirmare nu s-a incarcat corect."
        )

        #verificam ca facilitatea introdusa chiar se regaseste in textul de pe ecran
        assert selected_facility in confirmation_text, "Facilitatea salvata nu apare pe ecranul de confirmare!"