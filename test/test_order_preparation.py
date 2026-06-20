import allure

import data
from pages.route_page import RoutePage


@allure.feature("Подготовка к заказу такси")
class TestOrderPreparation:
    @allure.story("Переключение вида маршрута")
    @allure.title("Смена активного таба и пересчёт стоимости при переключении режимов")
    def test_switching_route_modes_changes_active_tab_and_recalculates(
        self, route_page: RoutePage
    ):
        route_page.select_route_mode(data.ROUTE_MODE_OPTIMAL)
        optimal_cost = route_page.get_route_cost()
        optimal_mode = route_page.get_active_route_mode()

        route_page.select_route_mode(data.ROUTE_MODE_FAST)
        fast_cost = route_page.get_route_cost()
        fast_mode = route_page.get_active_route_mode()

        assert optimal_mode == data.ROUTE_MODE_OPTIMAL
        assert fast_mode == data.ROUTE_MODE_FAST
        assert optimal_cost != fast_cost

    @allure.story("Свой маршрут")
    @allure.title("В режиме Свой доступны все типы передвижения")
    def test_custom_route_mode_enables_transport_types(self, route_page: RoutePage):
        route_page.select_route_mode(data.ROUTE_MODE_CUSTOM)

        assert route_page.get_active_route_mode() == data.ROUTE_MODE_CUSTOM
        assert route_page.are_transport_types_enabled()

    @allure.story("Быстрый маршрут")
    @allure.title("В режиме Быстрый активна кнопка Вызвать такси")
    def test_fast_route_mode_call_taxi_button_is_active(self, route_page: RoutePage):
        route_page.select_route_mode(data.ROUTE_MODE_FAST)

        assert route_page.get_active_route_mode() == data.ROUTE_MODE_FAST
        assert route_page.is_order_button_displayed()
        assert route_page.is_order_button_enabled()
        assert route_page.get_order_button_text() == data.ORDER_BUTTON_CALL_TAXI

    @allure.story("Свой маршрут и Драйв")
    @allure.title("В режиме Свой с типом Драйв активна кнопка Забронировать")
    def test_custom_drive_mode_book_button_is_active(self, route_page: RoutePage):
        route_page.select_route_mode(data.ROUTE_MODE_CUSTOM)
        route_page.select_transport_type(data.TRANSPORT_DRIVE)

        assert route_page.get_active_route_mode() == data.ROUTE_MODE_CUSTOM
        assert route_page.is_order_button_displayed()
        assert route_page.is_order_button_enabled()
        assert route_page.get_order_button_text() == data.ORDER_BUTTON_BOOK
