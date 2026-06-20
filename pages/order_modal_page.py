from selenium.webdriver.support.ui import WebDriverWait

import data
from pages.base_page import BasePage
from pages.locators.order_modal_page_locators import OrderModalPageLocators


class OrderModalPage(BasePage):
  def __init__(self, driver):
    super().__init__(driver)
    self.order_wait = WebDriverWait(driver, data.ORDER_SEARCH_TIMEOUT)

  def wait_for_search_car_modal(self):
    self.wait_until_text_present(
      OrderModalPageLocators.ORDER_TITLE, data.SEARCH_CAR_TITLE
    )

  def is_search_car_modal_displayed(self):
    return (
      self.is_displayed(OrderModalPageLocators.ORDER_MODAL)
      and data.SEARCH_CAR_TITLE in self.get_text(OrderModalPageLocators.ORDER_TITLE)
    )

  def is_search_timer_displayed(self):
    return self.is_displayed(OrderModalPageLocators.ORDER_TIMER)

  def is_cancel_button_displayed(self):
    return self.is_displayed(OrderModalPageLocators.CANCEL_BUTTON)

  def is_details_button_displayed(self):
    return self.is_displayed(OrderModalPageLocators.DETAILS_BUTTON)

  def wait_for_order_completion(self):
    self.order_wait.until(
      lambda driver: data.ORDER_COMPLETED_TITLE_PART
      in driver.find_element(*OrderModalPageLocators.ORDER_TITLE).text
    )

  def is_completed_order_displayed(self):
    title = self.get_text(OrderModalPageLocators.ORDER_TITLE)
    return data.ORDER_COMPLETED_TITLE_PART in title

  def is_car_number_displayed(self):
    return self.is_displayed(OrderModalPageLocators.CAR_NUMBER)

  def is_car_tariff_icon_displayed(self):
    return self.is_displayed(OrderModalPageLocators.CAR_TARIFF_ICON)

  def is_driver_rating_displayed(self):
    return self.is_displayed(OrderModalPageLocators.DRIVER_RATING)

  def open_order_details(self):
    self.click(OrderModalPageLocators.DETAILS_BUTTON)
    self.wait_until_visible(OrderModalPageLocators.DETAILS_PANEL)

  def get_details_cost_text(self):
    return self.get_text(OrderModalPageLocators.DETAILS_COST)

  def is_details_pickup_address_displayed(self):
    return self.is_displayed(OrderModalPageLocators.DETAILS_PICKUP_ADDRESS)

  def is_details_destination_address_displayed(self):
    return self.is_displayed(OrderModalPageLocators.DETAILS_DESTINATION_ADDRESS)

  def is_details_payment_method_displayed(self):
    return self.is_displayed(OrderModalPageLocators.DETAILS_PAYMENT_METHOD)

  def is_details_trip_info_displayed(self):
    return self.is_displayed(OrderModalPageLocators.DETAILS_TRIP_INFO)

  def cancel_order(self):
    self.click(OrderModalPageLocators.CANCEL_BUTTON)
    self.wait_until_invisible(OrderModalPageLocators.ORDER_MODAL)

  def is_order_modal_closed(self):
    elements = self.driver.find_elements(*OrderModalPageLocators.ORDER_MODAL)
    return len(elements) == 0
