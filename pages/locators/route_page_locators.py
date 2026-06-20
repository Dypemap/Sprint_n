from selenium.webdriver.common.by import By


class RoutePageLocators:
  ROUTE_BLOCK = (By.CSS_SELECTOR, ".type-picker.shown")
  ROUTE_MODE = (By.CSS_SELECTOR, ".modes-container .mode")
  ACTIVE_ROUTE_MODE = (By.CSS_SELECTOR, ".mode.active")
  TRANSPORT_TYPE = (By.CSS_SELECTOR, ".types-container .type")
  TRANSPORT_DRIVE = (By.CSS_SELECTOR, ".types-container .type.drive")
  ROUTE_COST = (By.CSS_SELECTOR, ".results-text .text")
  ROUTE_DURATION = (By.CSS_SELECTOR, ".results-text .duration")
  ORDER_BUTTON = (By.CSS_SELECTOR, ".results-container .button.round")
