import pytest
import allure
from data import PageItems, PageElements

class TestOrderProgressPage:

    @allure.title('Проверка блока поиска машины')
    @allure.description('Проверяем элементы блока поиска машины')
    @pytest.mark.parametrize("tariff", [(PageElements.tariffs_elements["Рабочий"])])
    def test_search_car_box_all_elements_available_true(self, fast_mode_order, order_in_progress, tariff):
        fast_mode_order.create_taxi_order(tariff)
        actual_title, timer_present, number_of_buttons = order_in_progress.confirm_car_search_in_progress_info()
        assert timer_present and actual_title == PageItems.search_car_title and number_of_buttons == PageItems.number_of_order_progress_buttons

    @allure.title('Проверка блока ожидания машины')
    @allure.description('Проверяем элементы блока ожидания машины')
    def test_verify_confirmed_order_info_true(self, fast_mode_order_created):
        title = fast_mode_order_created.get_confirmed_order_info()
        driver_info_as_expected = fast_mode_order_created.confirm_driver_info()
        car_info_as_expected = fast_mode_order_created.confirm_car_info()
        assert PageItems.car_arriving in title and driver_info_as_expected and car_info_as_expected

    @allure.title('Проверка соответствия стоимости поездки')
    @allure.description('Проверяем соответствие стоимости поездки с изначальным расчетом')
    def test_confirm_trip_cost_from_order_page_true(self, fast_mode_order_created_with_cost):
        initial_trip_cost, order_progress = fast_mode_order_created_with_cost
        actual_trip_cost = order_progress.confirm_trip_cost()
        assert initial_trip_cost == actual_trip_cost

    @allure.title('Отмена поездки')
    @allure.description('Проверяем возможность отмены поездки')
    @pytest.mark.xfail(reason="Кнопка отмены не работает")
    def test_cancel_in_progress_order_true(self, fast_mode_order_created_without_wait):
        assert fast_mode_order_created_without_wait.cancel_trip()
