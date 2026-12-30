import allure

from data import URLS
from pages.home_page import HomePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class TestNavigation:

    @allure.title("Проверка перехода на главную страницу Самоката")
    def test_scooter_logo_redirects_to_home_page(self, driver):
        wait = WebDriverWait(driver, 30)
        home_page = HomePage(driver)
        
        home_page.open_home_page() # открываем главную страницу
        home_page.click_top_order_button() # переходим на страницу оформления заказа
        home_page.click_scooter_logo() # возвращаемся на главную страницу через логотип
        wait.until(EC.url_to_be(URLS.HOME_PAGE)) # ждем загрузку страницы
        assert driver.current_url == URLS.HOME_PAGE # проверяем адрес



    @allure.title("Проверка перехода на главную страницу Дзена")
    def test_yandex_logo_redirects_to_dzen(self, driver):
        wait = WebDriverWait(driver, 30)
        home_page = HomePage(driver)
        home_page.open_home_page()
        original_window = driver.current_window_handle # запоминаем текущую вкладку
        windows_before = driver.window_handles # запоминаем открытые вкладки
        home_page.click_yandex_logo() # клик на логотип Яндекса
        wait.until(EC.new_window_is_opened(windows_before)) # ждём открытия новой вкладки
        new_window = [window for window in driver.window_handles if window != original_window][0] # находим новую вкладку
        driver.switch_to.window(new_window) # переключаемся на новую вкладку
        wait.until(EC.url_contains("dzen.ru")) # ожидание перехода на Дзен
        assert "dzen.ru" in driver.current_url # проверка 