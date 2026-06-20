from selenium.webdriver.common.by import By


class OrderModalPageLocators:
  ORDER_MODAL = (By.CSS_SELECTOR, ".order.shown")
  ORDER_TITLE = (By.CSS_SELECTOR, ".order-header-title")
  ORDER_TIMER = (By.CSS_SELECTOR, ".order-header-time")
  CAR_NUMBER = (By.CSS_SELECTOR, ".order-number .number")
  CAR_TARIFF_ICON = (By.CSS_SELECTOR, ".order-number img")
  DRIVER_RATING = (By.CSS_SELECTOR, ".order-btn-rating")
  DRIVER_NAME = (By.CSS_SELECTOR, ".order-btn-group .order-btn-rating + img + div, .order-btn-group div:last-child")
  CANCEL_BUTTON = (
    By.XPATH,
    "//div[contains(@class,'order-btn-group')]//div[text()='Отменить']/preceding-sibling::button",
  )
  DETAILS_BUTTON = (
    By.XPATH,
    "//div[contains(@class,'order-btn-group')]//div[text()='Детали']/preceding-sibling::button",
  )
  DETAILS_PANEL = (By.CSS_SELECTOR, ".order-details.shown")
  DETAILS_COST = (
    By.XPATH,
    "//div[contains(@class,'o-d-sh') and contains(text(),'Стоимость')]",
  )
  DETAILS_PICKUP_ADDRESS = (
    By.XPATH,
    "//div[@class='o-d-sh' and text()='Адрес подачи']/preceding-sibling::div",
  )
  DETAILS_DESTINATION_ADDRESS = (
    By.XPATH,
    "//div[@class='o-d-sh' and text()='Адрес назначения']/preceding-sibling::div",
  )
  DETAILS_PAYMENT_METHOD = (
    By.XPATH,
    "//div[@class='o-d-sh' and text()='Способ оплаты']/preceding-sibling::div",
  )
  DETAILS_TRIP_INFO = (
    By.XPATH,
    "//div[contains(@class,'o-d-h') and text()='Еще про поездку']",
  )
