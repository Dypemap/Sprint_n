from selenium.webdriver.common.by import By


class MainPageLocators:
  LOGO = (By.CSS_SELECTOR, ".logo")
  ADDRESS_FROM_INPUT = (By.ID, "from")
  ADDRESS_TO_INPUT = (By.ID, "to")
  MAP = (By.ID, "map")
  MAP_POINT = (By.CSS_SELECTOR, "#map [class*='placemark-overlay']")
