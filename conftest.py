import pytest
from selenium import webdriver

import data
from pages.main_page import MainPage
from pages.order_modal_page import OrderModalPage
from pages.route_page import RoutePage
from pages.taxi_order_page import TaxiOrderPage


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(0)
    yield browser
    browser.quit()


@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.open()
    return page


@pytest.fixture
def route_page(main_page):
    main_page.set_addresses(data.ADDRESS_FROM, data.ADDRESS_TO)
    route = RoutePage(main_page.driver)
    route.wait_for_route_block()
    return route


@pytest.fixture
def taxi_order_page(route_page):
    route_page.wait_for_order_button()
    route_page.click_order_button()
    order_page = TaxiOrderPage(route_page.driver)
    order_page.wait_for_tariff_block()
    return order_page


@pytest.fixture
def order_modal_page(taxi_order_page):
    taxi_order_page.select_tariff(data.TARIFF_WORK)
    taxi_order_page.toggle_laptop_table_requirement()
    return taxi_order_page.confirm_order()
