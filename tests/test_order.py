import allure
import pytest

from pages.home_page import HomePage
from pages.order_page import OrderPage
from data import FirstUser, SecondUser


class TestOrder:
    @pytest.mark.parametrize(
        'user, order_button',
        [
            (FirstUser, 'top'),
            (SecondUser, 'bottom')
        ]
    )
    @allure.title("Проверка успешного оформления заказа")
    @allure.description("Проверяем оформление заказа с разными данными и через разные точки входа")
    def test_successful_order(self, driver, user, order_button):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)
        home_page.open_home_page() # открываем главную страницу

        # выбираем точку входа
        if order_button == 'top':
            home_page.click_top_order_button()
        else:
            home_page.click_bottom_order_button()

        order_page.order(user.fname, user.sname, user.address, user.metro, user.phone) # заполняем первую форму
        order_page.about_order(user.order_date, user.rent_period, user.color, user.comment) # заполняем вторую форму
        order_page.confirm_order() # подтверждаем оформление заказа

        success_message = order_page.get_success_message() # проверяем успешное создание заказа
        assert 'Заказ оформлен' in success_message