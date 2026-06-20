from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

import data
from pages.base_page import BasePage
from pages.locators.taxi_order_page_locators import TaxiOrderPageLocators
from pages.order_modal_page import OrderModalPage
from pages.phone_modal_page import PhoneModalPage


class TaxiOrderPage(BasePage):
  def wait_for_tariff_block(self):
    self.wait_until_visible(TaxiOrderPageLocators.TARIFF_BLOCK)

  def get_tariffs_count(self):
    self.wait_for_tariff_block()
    return len(self.find_all(TaxiOrderPageLocators.TARIFF_CARD))

  def is_active_tariff_displayed(self):
    return self.is_displayed(TaxiOrderPageLocators.ACTIVE_TARIFF)

  def select_tariff(self, tariff_name):
    tariff_locator = (
      By.XPATH,
      f"//div[@class='tcard-title' and text()='{tariff_name}']/..",
    )
    card = self.wait_until_visible(tariff_locator)
    self.driver.execute_script(
      'arguments[0].scrollIntoView({inline: "center"});', card
    )
    card.click()
    self.wait_until_visible(TaxiOrderPageLocators.ACTIVE_TARIFF)

  def get_active_tariff_price(self):
    return self.get_text(TaxiOrderPageLocators.ACTIVE_TARIFF_PRICE)

  def get_tariff_tooltip_description(self, tariff_name):
    tariff_locator = (
      By.XPATH,
      f"//div[@class='tcard-title' and text()='{tariff_name}']/..",
    )
    card = self.wait_until_present(tariff_locator)
    self.driver.execute_script(
      'arguments[0].scrollIntoView({inline: "center", block: "nearest"});', card
    )
    card.click()
    info_button = card.find_element(*TaxiOrderPageLocators.TARIFF_INFO_BUTTON)
    ActionChains(self.driver).move_to_element(info_button).perform()
    self.driver.execute_script(
      'arguments[0].dispatchEvent(new MouseEvent("mouseover", {bubbles: true}));',
      info_button,
    )
    tooltip_id = info_button.get_attribute("data-for")
    description_locator = (By.CSS_SELECTOR, f"#{tooltip_id} .i-dPrefix")
    self.wait_until_visible(description_locator)
    return self.get_text(description_locator)

  def is_phone_field_displayed(self):
    return self.is_displayed(TaxiOrderPageLocators.PHONE_FIELD)

  def is_payment_field_displayed(self):
    return self.is_displayed(TaxiOrderPageLocators.PAYMENT_FIELD)

  def is_comment_field_displayed(self):
    return self.is_displayed(TaxiOrderPageLocators.COMMENT_INPUT)

  def is_requirements_block_displayed(self):
    return self.is_displayed(TaxiOrderPageLocators.REQUIREMENTS_HEADER)

  def toggle_laptop_table_requirement(self):
    checkbox = self.wait_until_present(TaxiOrderPageLocators.LAPTOP_TABLE_CHECKBOX)
    self.driver.execute_script("arguments[0].click();", checkbox)

  def get_place_order_button_text(self):
    return self.get_text(TaxiOrderPageLocators.PLACE_ORDER_BUTTON_TEXT)

  def click_place_order(self):
    self.click(TaxiOrderPageLocators.PLACE_ORDER_BUTTON)
    self._complete_phone_verification_if_needed()

  def confirm_order(self):
    self.click_place_order()
    order_modal = OrderModalPage(self.driver)
    order_modal.wait_for_search_car_modal()
    return order_modal

  def _complete_phone_verification_if_needed(self):
    phone_modal = PhoneModalPage(self.driver)
    if phone_modal.is_open():
      phone_modal.complete_verification()
