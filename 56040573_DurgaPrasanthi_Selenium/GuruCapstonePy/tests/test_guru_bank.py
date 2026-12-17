from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.config_reader import get_config
from utils.excel_util import get_credentials_from_excel


def perform_login(driver):
    login_page = LoginPage(driver)
    excel_path = get_config("excel", "path")
    sheet_name = get_config("excel", "sheet_name")

    creds = get_credentials_from_excel(excel_path, sheet_name)
    user_id = creds["User ID"]
    password = creds["Password"]

    login_page.enter_user_id(user_id)
    assert login_page.get_user_id_value() == user_id, "User ID was not populated!"

    login_page.enter_password(password)
    login_page.click_login()
    return HomePage(driver)


# TC-1: Validate login page title
def test_tc1_login_page_title(driver):
    login_page = LoginPage(driver)
    expected_title = get_config("app", "login_page_title")
    assert login_page.get_page_title() == expected_title


# TC-2: Validate UI elements on login page
def test_tc2_login_page_ui_elements(driver):
    login_page = LoginPage(driver)
    assert login_page.is_login_button_displayed(), "LOGIN button not displayed"
    assert login_page.is_reset_button_displayed(), "RESET button not displayed"
    assert login_page.is_user_id_displayed(), "UserID field not displayed"
    assert login_page.is_password_displayed(), "Password field not displayed"


# TC-3: Successful login using Excel credentials
def test_tc3_successful_login(driver):
    home_page = perform_login(driver)
    expected_title = get_config("app", "home_page_title")
    assert home_page.get_page_title() == expected_title


# TC-4: Validate Home Page title after login
def test_tc4_home_page_title(driver):
    home_page = perform_login(driver)
    expected_title = get_config("app", "home_page_title")
    assert home_page.get_page_title() == expected_title


# TC-5: Validate UI elements on Home Screen (Manager, New Customer)
def test_tc5_home_page_ui_elements(driver):
    home_page = perform_login(driver)
    assert home_page.is_manager_link_displayed(), "Manager hyperlink not displayed"
    assert home_page.is_new_customer_link_displayed(), "New Customer hyperlink not displayed"