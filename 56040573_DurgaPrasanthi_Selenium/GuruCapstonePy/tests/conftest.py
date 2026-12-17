import pytest
from utils.config_reader import get_config
from utils.driver_factory import init_driver


@pytest.fixture(scope="function")
def driver():
    browser = get_config("app", "browser")
    url = get_config("app", "url")

    web_driver = init_driver(browser)
    web_driver.get(url)
    yield web_driver
    web_driver.quit()