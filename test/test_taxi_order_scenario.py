import allure

import data
from pages.order_modal_page import OrderModalPage
from pages.taxi_order_page import TaxiOrderPage


@allure.feature("Сценарий заказа такси")
class TestTaxiOrderScenario:
    @allure.story("Окно ожидания машины")
    @allure.title("После заказа отображается окно поиска машины")
    def test_search_car_modal_is_displayed(self, order_modal_page: OrderModalPage):
        assert order_modal_page.is_search_car_modal_displayed()
        assert order_modal_page.is_search_timer_displayed()
        assert order_modal_page.is_cancel_button_displayed()
        assert order_modal_page.is_details_button_displayed()

    @allure.story("Окно совершенного заказа")
    @allure.title("После поиска отображается окно совершенного заказа")
    def test_completed_order_modal_is_displayed(
        self, order_modal_page: OrderModalPage
    ):
        order_modal_page.wait_for_order_completion()

        assert order_modal_page.is_completed_order_displayed()
        assert order_modal_page.is_car_number_displayed()
        assert order_modal_page.is_car_tariff_icon_displayed()
        assert order_modal_page.is_driver_rating_displayed()
        assert order_modal_page.is_cancel_button_displayed()
        assert order_modal_page.is_details_button_displayed()

    @allure.story("Детали заказа")
    @allure.title("В деталях заказа указана стоимость выбранного тарифа")
    def test_order_details_display_selected_tariff_cost(
        self, taxi_order_page: TaxiOrderPage
    ):
        taxi_order_page.select_tariff(data.TARIFF_WORK)
        taxi_order_page.toggle_laptop_table_requirement()
        selected_price = taxi_order_page.get_active_tariff_price()
        order_modal_page = taxi_order_page.confirm_order()
        order_modal_page.wait_for_order_completion()
        order_modal_page.open_order_details()
        details_cost = order_modal_page.get_details_cost_text()

        assert order_modal_page.is_details_pickup_address_displayed()
        assert order_modal_page.is_details_destination_address_displayed()
        assert order_modal_page.is_details_payment_method_displayed()
        assert order_modal_page.is_details_trip_info_displayed()
        assert selected_price.replace(" ", "") in details_cost.replace(" ", "")

    @allure.story("Отмена заказа")
    @allure.title("Окно заказа закрывается после нажатия Отменить")
    def test_cancel_button_closes_order_modal(
        self, order_modal_page: OrderModalPage
    ):
        order_modal_page.wait_for_order_completion()
        order_modal_page.cancel_order()

        assert order_modal_page.is_order_modal_closed()
