import data
from pages.base_page import BasePage
from pages.locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
  def open(self):
    self.driver.get(data.BASE_URL)
    self.wait_until_visible(MainPageLocators.ADDRESS_FROM_INPUT)

  def set_address_from(self, address):
    field = self.wait_until_visible(MainPageLocators.ADDRESS_FROM_INPUT)
    field.clear()
    field.send_keys(address)
    self.click(MainPageLocators.LOGO)

  def set_address_to(self, address):
    field = self.wait_until_visible(MainPageLocators.ADDRESS_TO_INPUT)
    field.clear()
    field.send_keys(address)
    self.click(MainPageLocators.LOGO)

  def set_addresses(self, address_from, address_to):
    self.set_address_from(address_from)
    self.set_address_to(address_to)

  def wait_for_map_points_count(self, expected_count):
    self.wait.until(
      lambda driver: len(driver.find_elements(*MainPageLocators.MAP_POINT))
      == expected_count
    )

  def get_map_points_count(self):
    return len(self.find_all(MainPageLocators.MAP_POINT))

  def is_map_displayed(self):
    return self.is_displayed(MainPageLocators.MAP)
