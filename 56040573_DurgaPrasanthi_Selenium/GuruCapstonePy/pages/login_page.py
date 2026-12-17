from selenium.webdriver.common.by import By


class LoginPage:
    USER_ID_INPUT = (By.NAME, "uid")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def __init__(self, driver):
        self.driver = driver

    def get_page_title(self):
        return self.driver.title

    def is_user_id_displayed(self):
        return self.driver.find_element(*self.USER_ID_INPUT).is_displayed()

    def is_password_displayed(self):
        return self.driver.find_element(*self.PASSWORD_INPUT).is_displayed()

    def is_login_button_displayed(self):
        return self.driver.find_element(*self.LOGIN_BUTTON).is_displayed()

    def is_reset_button_displayed(self):
        return self.driver.find_element(*self.RESET_BUTTON).is_displayed()

    def enter_user_id(self, user_id):
        field = self.driver.find_element(*self.USER_ID_INPUT)
        field.clear()
        field.send_keys(user_id)

    def get_user_id_value(self):
        return self.driver.find_element(*self.USER_ID_INPUT).get_property("value")

    def enter_password(self, password):
        field = self.driver.find_element(*self.PASSWORD_INPUT)
        field.clear()
        field.send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()