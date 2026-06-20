import data
from pages.base_page import BasePage
from pages.locators.phone_modal_page_locators import PhoneModalPageLocators


class PhoneModalPage(BasePage):
  def is_open(self):
    return bool(self.find_all(PhoneModalPageLocators.PHONE_MODAL))

  def enter_phone_and_confirm(self):
    phone_input = self.wait_until_visible(PhoneModalPageLocators.PHONE_INPUT)
    phone_input.send_keys(data.PHONE_NUMBER)
    self.find_all(PhoneModalPageLocators.CONFIRM_BUTTON)[0].click()

  def enter_sms_code_and_confirm(self):
    code_input = self.wait_until_visible(PhoneModalPageLocators.SMS_CODE_INPUT)
    code_input.send_keys(data.SMS_CODE)
    self.find_all(PhoneModalPageLocators.CONFIRM_BUTTON)[0].click()

  def complete_verification(self):
    self.enter_phone_and_confirm()
    self.enter_sms_code_and_confirm()
