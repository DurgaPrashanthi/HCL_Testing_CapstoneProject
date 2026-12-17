from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver):
        self.driver = driver

    def get_page_title(self):
        # Wait until the home page finishes loading after login
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.MANAGER_LINK)
        )
        return self.driver.title

    def is_manager_link_displayed(self):
        return self.driver.find_element(*self.MANAGER_LINK).is_displayed()

    def is_new_customer_link_displayed(self):
        return self.driver.find_element(*self.NEW_CUSTOMER_LINK).is_displayed()