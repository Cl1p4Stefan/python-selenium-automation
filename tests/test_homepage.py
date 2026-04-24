import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestHomePage:
    """
    Elements of home page
    """

    @pytest.mark.smoke
    def test_hamburger_menu_opens_login(self, driver):
        """
        Check lateral menu functionality
        """

        # 1. Navigate on first page
        driver.get("https://katalon-demo-cura.herokuapp.com/")
        wait = WebDriverWait(driver, timeout=10)

        # 2. Click on hamburger menu (top-right corner)
        menu_toggle = wait.until(
            EC.element_to_be_clickable((By.ID, "menu-toggle"))
        )
        menu_toggle.click()

        # 3. Wait for lateral menu to appear
        login_link = wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Login"))
        )
        login_link.click()

        # 4. Check if we are redirected to the login page
        assert "profile.php#login" in driver.current_url, "Menu did NOT redirect to login page!"

    @pytest.mark.smoke
    def test_hamburger_menu_home_navigation(self, driver):
        """
        Verify that the 'Home' link in the sidebar (hamburger menu)
        correctly navigates back to the root URL
        from a different page
        """

        # 1. Start on a different page (e.g. the login page)
        driver.get("https://katalon-demo-cura.herokuapp.com/profile.php#login")
        wait = WebDriverWait(driver, timeout=10)

        # 2. Click the hamburger menu
        menu_toggle = wait.until(
            EC.element_to_be_clickable((By.ID, "menu-toggle"))
        )
        menu_toggle.click()

        # 3. Wait for the sidebar to open and click 'Home'
        home_link = wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Home"))
        )
        home_link.click()

        # 4. Verify we are back on the base URL
        assert driver.current_url == "https://katalon-demo-cura.herokuapp.com/", "Navigation to home failed"

    @pytest.mark.smoke
    def test_email_link_configuration(self, driver):
        """
        Check if the email link has the 'mailto:' attribute correctly set up
        We don't click on the button not to trigger OS apps (Outlook),
        we only check the configuration in DOM
        """

        driver.get("https://katalon-demo-cura.herokuapp.com/")
        wait = WebDriverWait(driver, timeout = 10)

        # We find the element by text
        email_link = wait.until(
            EC.presence_of_element_located((By.LINK_TEXT, "info@katalon.com"))
        )

        # Extract the destination of the link
        href_value = email_link.get_attribute("href")

        #Check if it's a mailto valid link
        assert href_value == "mailto:info@katalon.com", f"The email link is wrong: {href_value}"

    @pytest.mark.regression
    def test_sidebar_unauthenticated_state(self, driver):
        """ 
        Check lateral menu for unauthenticated user
        He should see 'home' and 'login' only
        """
        driver.get("https://katalon-demo-cura.herokuapp.com/")
        wait = WebDriverWait(driver, timeout=10)

        #we open the menu
        wait.until(
            EC.element_to_be_clickable((By.ID, "menu-toggle"))
        ).click()

        #we check login option exists
        login_link = wait.until(
            EC.visibility_of_element_located((By.LINK_TEXT, "Login"))
        )
        assert login_link.is_displayed(), "Login option is missing for guest"

        #we check if there is NO Logout option
        logout_elements = driver.find_elements(By.LINK_TEXT, "Logout")
        assert len(logout_elements) == 0 or not logout_elements[0].is_displayed(), "A guest should not see Logout!"

    @pytest.mark.regression
    def test_sidebar_authenticated_state(self, logged_in_driver):
        """
        Check lateral menu for logged in user
        The user should see 'History', 'Profile', 'Logout' and NO 'Login'
        """
        wait = WebDriverWait(logged_in_driver, timeout=10)
        
        # We open the menu (we are logged in thanks to the fixture)
        wait.until(EC.element_to_be_clickable((By.ID, "menu-toggle"))).click()
        
        # We check options appeared
        assert wait.until(EC.visibility_of_element_located((By.LINK_TEXT, "History"))).is_displayed()
        assert wait.until(EC.visibility_of_element_located((By.LINK_TEXT, "Profile"))).is_displayed()
        assert wait.until(EC.visibility_of_element_located((By.LINK_TEXT, "Logout"))).is_displayed()
        
        # We check 'Login' disappeared
        login_elements = logged_in_driver.find_elements(By.LINK_TEXT, "Login")
        assert len(login_elements) == 0 or not login_elements[0].is_displayed(), "No Login should be displayed for logged in user!" 


    @pytest.mark.regression
    @pytest.mark.parametrize("menu_item, expected_url", [
        ("History", "history.php#history"),
        ("Profile", "profile.php#profile")
    ])
    def test_authenticated_navigation(self, logged_in_driver, menu_item, expected_url):
        """
        Check if the buttons from side menu (history and profile)
        navigate to the correct pages.
        used parametrize to avoid creating 2 testscases which do the same thing
        """
        wait = WebDriverWait(logged_in_driver, timeout=10)
        
        #we open the menu and then click on the option given by the parameter
        wait.until(
            EC.element_to_be_clickable((By.ID, "menu-toggle"))
        ).click()

        wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, menu_item))
        ).click()
        
        # We check that the URL changed correctly
        assert expected_url in logged_in_driver.current_url, f"Navigation to {menu_item} failed!"


    @pytest.mark.smoke
    def test_logout_destroys_session(self, logged_in_driver):
        """
        We check the logout functionality if it actually logs you out
        Assertion: after logout, user is redirected to homepage
        and lateral menu becomes the menu for guest (Login appears again)
        """
        wait = WebDriverWait(logged_in_driver, timeout=10)
        
        # 1. We are logged in, we click on Logout
        wait.until(
            EC.element_to_be_clickable((By.ID, "menu-toggle"))
        ).click()

        wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Logout"))
        ).click()
        
        # 2. We check we are thrown to the Homepage
        assert logged_in_driver.current_url == "https://katalon-demo-cura.herokuapp.com/"
        
        # 3. We check the session was destroyed
        # We open the menu again and check if Login is there
        wait.until(
            EC.element_to_be_clickable((By.ID, "menu-toggle"))
        ).click()

        login_link = wait.until(
            EC.visibility_of_element_located((By.LINK_TEXT, "Login"))
        )
        
        assert login_link.is_displayed(), "Session was not destroyed. Login button is missing"        