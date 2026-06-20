from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import data


class BasePage:
  def __init__(self, driver):
    self.driver = driver
    self.wait = WebDriverWait(driver, data.DEFAULT_TIMEOUT)

  def find(self, locator):
    return self.driver.find_element(*locator)

  def find_all(self, locator):
    return self.driver.find_elements(*locator)

  def wait_until_visible(self, locator):
    return self.wait.until(EC.visibility_of_element_located(locator))

  def wait_until_clickable(self, locator):
    return self.wait.until(EC.element_to_be_clickable(locator))

  def wait_until_present(self, locator):
    return self.wait.until(EC.presence_of_element_located(locator))

  def wait_until_text_present(self, locator, text):
    return self.wait.until(EC.text_to_be_present_in_element(locator, text))

  def wait_until_invisible(self, locator):
    return self.wait.until(EC.invisibility_of_element_located(locator))

  def click(self, locator):
    self.wait_until_clickable(locator).click()

  def get_text(self, locator):
    return self.wait_until_visible(locator).text

  def is_displayed(self, locator):
    return self.wait_until_visible(locator).is_displayed()
