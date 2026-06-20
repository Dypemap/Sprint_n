import allure
import pytest

import data
from pages.taxi_order_page import TaxiOrderPage


@allure.feature("Заказ тарифа Такси")
class TestTaxiTariffOrder:
    @allure.story("Форма заказа такси")
    @allure.title("Отображаются шесть тарифов, один из них активный")
    def test_taxi_order_form_displays_six_tariffs_with_one_active(
        self, taxi_order_page: TaxiOrderPage
    ):
        tariffs_count = taxi_order_page.get_tariffs_count()

        assert tariffs_count == data.TARIFFS_COUNT
        assert taxi_order_page.is_active_tariff_displayed()

    @allure.story("Описание тарифов")
    @allure.title("Всплывающее окно с описанием тарифа {tariff_name}")
    @pytest.mark.parametrize(
        "tariff_name",
        [
            data.TARIFF_WORK,
            pytest.param(
                data.TARIFF_SLEEPY,
                marks=pytest.mark.xfail(
                    reason="Описание тарифа Сонный не соответствует ТЗ"
                ),
            ),
            data.TARIFF_VACATION,
            pytest.param(
                data.TARIFF_TALKATIVE,
                marks=pytest.mark.xfail(
                    reason="Описание тарифа Разговорчивый не соответствует ТЗ"
                ),
            ),
            data.TARIFF_COMFORTING,
            data.TARIFF_GLOSSY,
        ],
    )
    def test_tariff_tooltip_displays_expected_description(
        self, taxi_order_page: TaxiOrderPage, tariff_name: str
    ):
        description = taxi_order_page.get_tariff_tooltip_description(tariff_name)
        expected_description = data.TARIFF_DESCRIPTIONS[tariff_name]

        assert description == expected_description

    @allure.story("Форма заказа такси")
    @allure.title("Под тарифами отображаются поля формы заказа")
    def test_taxi_order_form_displays_required_fields(
        self, taxi_order_page: TaxiOrderPage
    ):
        assert taxi_order_page.is_phone_field_displayed()
        assert taxi_order_page.is_payment_field_displayed()
        assert taxi_order_page.is_comment_field_displayed()
        assert taxi_order_page.is_requirements_block_displayed()
        assert (
            taxi_order_page.get_place_order_button_text()
            == data.ORDER_BUTTON_PLACE_ORDER
        )
