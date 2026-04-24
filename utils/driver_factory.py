from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager

def get_driver(browser: str = "chrome") -> webdriver.Chrome:
    """
    Returns a WebDriver configured instance
    It supports future extensions for Firefox, Edge etc.
    """
    if browser.lower() == "chrome":
        options = webdriver.ChromeOptions()
        # headless in CI/CD (Jenkins)
        # options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--incognito") #to avoid unwanted pop-ups
        
        #stop password popups
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }
        options.add_experimental_option("prefs", prefs)
        #stop the "Chrome is being controlled by automated sw" bar
        options.add_experimental_option("excludeSwitches", ["enable-automation"])

        return webdriver.Chrome(options = options)
    
    raise ValueError(f"'{browser}' browser is unsupported at the moment.")