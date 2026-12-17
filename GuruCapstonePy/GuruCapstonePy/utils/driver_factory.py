from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager


def init_driver(browser_name):
  browser = browser_name.strip().lower()
  if browser == "chrome":
    driver = webdriver.Chrome()
  elif browser == "edge":
    driver = webdriver.Edge(
        service=EdgeService(EdgeChromiumDriverManager().install())
    )
  else:
    raise ValueError(f"Unsupported browser in config.ini: {browser_name}")

  driver.maximize_window()
  driver.implicitly_wait(10)
  return driver