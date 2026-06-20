from selenium.webdriver.common.by import By


class TaxiOrderPageLocators:
  TARIFF_BLOCK = (By.CSS_SELECTOR, ".tariff-picker.shown")
  TARIFF_CARD = (By.CSS_SELECTOR, ".tariff-cards .tcard")
  ACTIVE_TARIFF = (By.CSS_SELECTOR, ".tcard.active")
  ACTIVE_TARIFF_PRICE = (By.CSS_SELECTOR, ".tcard.active .tcard-price")
  TARIFF_TITLE = (By.CSS_SELECTOR, ".tcard-title")
  TARIFF_INFO_BUTTON = (By.CSS_SELECTOR, ".i-button.tcard-i")
  TARIFF_DESCRIPTION = (By.CSS_SELECTOR, ".i-dPrefix")
  PHONE_FIELD = (By.CSS_SELECTOR, ".np-text")
  PAYMENT_FIELD = (By.CSS_SELECTOR, ".pp-text")
  COMMENT_INPUT = (By.ID, "comment")
  COMMENT_LABEL = (By.CSS_SELECTOR, "label[for='comment']")
  REQUIREMENTS_HEADER = (By.CSS_SELECTOR, ".reqs-head")
  LAPTOP_TABLE_CHECKBOX = (By.CSS_SELECTOR, ".r-type-switch .switch-input")
  PLACE_ORDER_BUTTON = (By.CSS_SELECTOR, ".smart-button")
  PLACE_ORDER_BUTTON_TEXT = (By.CSS_SELECTOR, ".smart-button-main")
