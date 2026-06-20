from selenium.webdriver.common.by import By


class PhoneModalPageLocators:
  PHONE_MODAL = (By.CSS_SELECTOR, ".number-picker.open")
  PHONE_INPUT = (By.ID, "phone")
  SMS_CODE_INPUT = (By.ID, "code")
  CONFIRM_BUTTON = (By.CSS_SELECTOR, ".number-picker .button.full")
