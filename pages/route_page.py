from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

import data
from pages.base_page import BasePage
from pages.locators.route_page_locators import RoutePageLocators


class RoutePage(BasePage):
  def wait_for_route_block(self):
    self.wait_until_visible(RoutePageLocators.ROUTE_BLOCK)

  def is_route_block_displayed(self):
    return self.is_displayed(RoutePageLocators.ROUTE_BLOCK)

  def select_route_mode(self, mode_name):
    current_mode = self.get_text(RoutePageLocators.ACTIVE_ROUTE_MODE)
    if current_mode != mode_name:
      mode_locator = (By.XPATH, f"//div[@class='mode' and text()='{mode_name}']")
      self.click(mode_locator)
      self.wait.until(
        lambda driver: driver.find_element(*RoutePageLocators.ACTIVE_ROUTE_MODE).text
        == mode_name
      )
    self.wait_until_visible(RoutePageLocators.ROUTE_COST)

  def wait_for_order_button(self):
    self.wait_until_clickable(RoutePageLocators.ORDER_BUTTON)

  def get_active_route_mode(self):
    return self.get_text(RoutePageLocators.ACTIVE_ROUTE_MODE)

  def get_route_cost(self):
    return self.get_text(RoutePageLocators.ROUTE_COST)

  def get_route_duration(self):
    return self.get_text(RoutePageLocators.ROUTE_DURATION)

  def select_transport_type(self, transport_index):
    transport_types = self.wait.until(
      EC.presence_of_all_elements_located(RoutePageLocators.TRANSPORT_TYPE)
    )
    transport_types[transport_index].click()
    self.wait_until_visible(RoutePageLocators.ROUTE_COST)

  def are_transport_types_enabled(self):
    transport_types = self.find_all(RoutePageLocators.TRANSPORT_TYPE)
    return all("disabled" not in transport_type.get_attribute("class") for transport_type in transport_types)

  def is_order_button_displayed(self):
    return self.is_displayed(RoutePageLocators.ORDER_BUTTON)

  def is_order_button_enabled(self):
    button = self.wait_until_visible(RoutePageLocators.ORDER_BUTTON)
    return button.is_enabled() and button.is_displayed()

  def get_order_button_text(self):
    return self.get_text(RoutePageLocators.ORDER_BUTTON)

  def click_order_button(self):
    self.wait_for_order_button()
    self.click(RoutePageLocators.ORDER_BUTTON)
