import pytest
from selenium import webdriver

URL = "https://www.s7.ru/ru/"

def get_default_chrome_options():
    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.accept_insecure_certs = True
    options.page_load_strategy = 'normal'
    options.browser_version = 'stable'
    options.add_argument(
    f"--user-agent={'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.135 YaBrowser/21.6.2.855 Yowser/2.5 Safari/537.36'}")
    options.add_experimental_option("useAutomationExtension", False)
    return options

@pytest.fixture(scope="module")
def driverChrome():
    """Initializes and returns a Chrome WebDriver instance."""
    print("\nInitializing WebDriverCHROME...")
    driver = webdriver.Chrome(options=get_default_chrome_options())
    driver.maximize_window()
    driver.implicitly_wait(0.5)
    yield driver
    driver.quit()


@pytest.fixture(scope="module")
def driverEdge():
    print("\nInitializing WebDriverEDGE...")
    driver = webdriver.Edge()
    driver.maximize_window()
    print("\nQuitting WebDriverEDGE...")
    driver.quit()
