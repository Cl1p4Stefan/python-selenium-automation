# CURA Healthcare — Test Automation

End-to-end UI automation suite for the CURA Healthcare Service demo platform, built as a technical proof of concept demonstrating production-ready QA engineering practices.

## Tech Stack

| Layer           | Technology                                                |
| --------------- | --------------------------------------------------------- |
| Language        | Python 3.12                                               |
| Test Framework  | Pytest 8.1                                                |
| UI Automation   | Selenium WebDriver                                        |
| Architecture    | Page Object Model (POM)              
| CI/CD Blueprint | Jenkins (Declarative Pipeline)                            |
| Reporting       | pytest-html                                               |

## Project Structure

cura_poc/
├── pages/ # Page Objects — UI interaction
│ ├── login_page.py
│ ├── appointment_page.py
│ └── confirmation_page.py
├── tests/ # Test suites
│ ├── test_login.py
│ ├── test_appointments.py
│ └── test_homepage.py
├── utils/
│ └── driver_factory.py # Browser abstraction & configurations
├── conftest.py # Pytest fixtures (setup/teardown/auth state)
├── pytest.ini # Pytest configuration & markers
├── Jenkinsfile # CI/CD declarative pipeline blueprint
└── requirements.txt # Project dependencies

## Test coverage:

Suite: Login
Focus Areas: Valid credentials, wrong password, empty fields
Markerks: smoke, regression

Suite: Appointments
Focus Areas: Parametrized booking flows, data integrity checks across pages, E2E loop
Markerks: smoke, regression

Suite: Homepage
Focus Areas: Session management (Guest vs Authenticated states), secure logout, hidden sidebar navigation, email link validation
Markerks: smoke, regression

## Key Engineering Decisions

**Explicit Waits only**: zero `time.sleep()` or implicit waits.
all synchronisation is handled via `WebDriverWait` with appropriate `ExpectedConditions`

**Fixture composition**: `logged_in_driver` builds on top of `driver`,
keeping authentication logic in one place. Any change to the login flow
requires a single file modification

**Parameterized tests**: booking scenarios use `pytest.mark.parametrize`
with named `ids`, producing readable output in both terminal and HTML reports
without duplicating test logic

**Fail fast CI strategy**: Smoke suite gates the Regression suite in Jenkins.
A broken critical path stops the pipeline immediately, preserving agent capacity

**Page Transitions**: Page Object methods return instances of the next page (e.g., book_appointment returns ConfirmationPage)

## Local setup

1. Clone the repository
   git clone https://github.com/Cl1p4Stefan/python-selenium-automation.git
   cd python-selenium-automation

2. Create and activate virtual environment
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1 # On Windows

3. Install dependencies
   pip install -r requirements.txt

4. Run tests (Examples)
   pytest # Run all tests
   pytest tests/test_login.py -v # Run specific suite
   pytest tests/test_login.py::TestLogin::test_login_with_wrong_password # for specific test case
