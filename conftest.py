import pytest
from urls import Urls
from selenium import webdriver
from data import Addresses
from pages.main_page import MainPage
from pages.order_taxi_page import OrderTaxiPage
from pages.order_progress_page import OrderProgressPage
from data import PageElements

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.set_window_size(1440, 1100)
    driver.get(Urls.BASE_URL)    
    yield driver
    driver.quit()

@pytest.fixture
def main_page_with_route(driver):
    main_page = MainPage(driver)
    main_page.fill_in_addresses(Addresses.starting_address, Addresses.destination_address)
    return main_page

@pytest.fixture
def fast_mode_order(driver, main_page_with_route):
    order_taxi = OrderTaxiPage(driver)
    main_page_with_route.click_on_order_taxi_button()
    return order_taxi

@pytest.fixture
def fast_mode_order_created(driver, main_page_with_route, order_in_progress):
    order_taxi = OrderTaxiPage(driver)
    main_page_with_route.click_on_order_taxi_button()
    order_taxi.create_taxi_order(PageElements.tariffs_elements["Рабочий"])
    order_progress = OrderProgressPage(driver)
    order_progress.wait_for_timer_to_finish()
    return order_progress

@pytest.fixture
def fast_mode_order_created_without_wait(driver, main_page_with_route, order_in_progress):
    order_taxi = OrderTaxiPage(driver)
    main_page_with_route.click_on_order_taxi_button()
    order_taxi.create_taxi_order(PageElements.tariffs_elements["Рабочий"])
    order_progress = OrderProgressPage(driver)
    return order_progress

@pytest.fixture
def fast_mode_order_created_with_cost(driver, main_page_with_route, order_in_progress):
    order_taxi = OrderTaxiPage(driver)
    trip_cost = main_page_with_route.get_trip_cost_formated()
    main_page_with_route.click_on_order_taxi_button()
    order_taxi.create_taxi_order(PageElements.tariffs_elements["Рабочий"])
    order_progress = OrderProgressPage(driver)
    return trip_cost, order_progress

@pytest.fixture
def order_in_progress(driver):
    order_progress = OrderProgressPage(driver)
    return order_progress
