import allure

import data
from pages.main_page import MainPage
from pages.route_page import RoutePage


@allure.feature("Отрисовка маршрута")
class TestRouteRendering:
    @allure.story("Точки маршрута на карте")
    @allure.title("На карте отображаются две точки при разных адресах")
    def test_map_displays_two_route_points_for_different_addresses(
        self, main_page: MainPage
    ):
        main_page.set_addresses(data.ADDRESS_FROM, data.ADDRESS_TO)
        RoutePage(main_page.driver).wait_for_route_block()
        main_page.wait_for_map_points_count(data.MAP_POINTS_COUNT)
        points_count = main_page.get_map_points_count()

        assert main_page.is_map_displayed()
        assert points_count == data.MAP_POINTS_COUNT
