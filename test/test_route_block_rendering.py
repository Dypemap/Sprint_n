import allure

import data
from pages.main_page import MainPage
from pages.route_page import RoutePage


@allure.feature("Отрисовка блока с выбором маршрута")
class TestRouteBlockRendering:
    @allure.story("Блок выбора маршрута")
    @allure.title("Блок маршрута отображается при разных адресах")
    def test_route_block_displayed_for_different_addresses(self, route_page: RoutePage):
        assert route_page.is_route_block_displayed()

    @allure.story("Блок выбора маршрута")
    @allure.title("Бесплатный маршрут отображается при одинаковых адресах")
    def test_route_block_displays_free_route_for_same_addresses(
        self, main_page: MainPage
    ):
        main_page.set_addresses(data.ADDRESS_FROM, data.ADDRESS_FROM)
        route_page = RoutePage(main_page.driver)
        route_page.wait_for_route_block()

        route_cost = route_page.get_route_cost()
        route_duration = route_page.get_route_duration()

        assert route_page.is_route_block_displayed()
        assert route_cost == data.SAME_ADDRESS_ROUTE_COST
        assert route_duration == data.SAME_ADDRESS_ROUTE_DURATION
