import allure

from data import URLS
from pages.base_page import BasePage
from locators.home_page_locators import HomePageLocators
from selenium.webdriver.support import expected_conditions as EC

class HomePage(BasePage):

    @allure.step("Открыть главную страницу Самоката")
    def open_home_page(self):
        self.driver.get(URLS.HOME_PAGE)

    @allure.step("Нажать кнопку Заказать сверху страницы")
    def click_top_order_button(self):
        buttons = self.driver.find_elements(*HomePageLocators.BUTTON_ORDER)
        buttons[0].click()

    @allure.step("Нажать кнопку Заказать снизу страницы")
    def click_bottom_order_button(self):
        buttons = self.driver.find_elements(*HomePageLocators.BUTTON_ORDER)
        self.driver.execute_script("arguments[0].scrollIntoView();", buttons[-1])
        self.wait.until(lambda driver: buttons[-1].is_displayed())
        buttons[-1].click()

    @allure.step("Проскролить до раздела Вопросы о важном")
    def scroll_to_questions(self):
        self.scroll_to_element(HomePageLocators.TOPIC_QUESTIONS)

    @allure.step("Открыть вопрос в разделе Вопросы о важном")
    def click_question(self, question_locator):
        self.scroll_to_element(question_locator)
        self.click_element_with_wait(question_locator)

    @allure.step("Получить ответ на вопрос")
    def get_question_answer(self, answer_locator):
        return self.get_text_from_element(answer_locator)

    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        self.click_element_with_wait(HomePageLocators.LOGO_SAMOKAT)

    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element_with_wait(HomePageLocators.LOGO_YANDEX)