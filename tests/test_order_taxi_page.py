import pytest
import allure
from data import PageElements, PageItems

class TestOrderTaxi:

    @allure.title('Проверка доступных тарифов')
    @allure.description('Проверяем все доступные тарифы и один должен быть активен')
    def test_all_tariffs_available_with_one_active_true(self, fast_mode_order):
        tariffs = fast_mode_order.list_of_tariff_names()
        number_of_active_tariffs = fast_mode_order.number_of_active_tariffs()
        assert tariffs == PageElements.tariffs and number_of_active_tariffs == PageItems.valid_number_of_active_tariffs

    @allure.title('Проверка информации тарифов')
    @allure.description('Проверяем информацию всех доступных тарифов')
    @pytest.mark.xfail(reason="Несоответствия в описании тарифов")
    def test_all_tariffs_have_proper_info_true(self, fast_mode_order):
        tariffs_info = fast_mode_order.get_all_tariffs_info()
        assert tariffs_info == PageElements.tariffs_info

    @allure.title('Проверка дополнительных опций')
    @allure.description('Проверяем дополнительные доступные опции в наличии')
    def test_all_additional_fields_available(self, fast_mode_order):
        additional_fields = fast_mode_order.list_of_additional_fields()
        assert additional_fields == PageElements.additional_fields_names
        