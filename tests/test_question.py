import pytest
import allure

from pages.home_page import HomePage
from locators.home_page_locators import HomePageLocators

class TestQuestion:

    @pytest.mark.parametrize(
        'question_locator, answer_locator',
        [
            (
                HomePageLocators.ACCORDION_HOWMUCH,
                HomePageLocators.ACCORD_BODY_HOWMUCH
            ),
            (
                HomePageLocators.ACCORDION_FEW,
                HomePageLocators.ACCORD_BODY_FEW
            ),
            (
                HomePageLocators.ACCORDION_RENTTIME,
                HomePageLocators.ACCORD_BODY_RENTTIME
            ),
            (
                HomePageLocators.ACCORDION_TODAY,
                HomePageLocators.ACCORD_BODY_TODAY
            ),
            (
                HomePageLocators.ACCORDION_PROLONG,
                HomePageLocators.ACCORD_BODY_PROLONG
            ),
            (
                HomePageLocators.ACCORDION_POWERBANK,
                HomePageLocators.ACCORD_BODY_POWERBANK
            ),
            (
                HomePageLocators.ACCORDION_CANCELL,
                HomePageLocators.ACCORD_BODY_CANCELL
            ),
            (
                HomePageLocators.ACCORDION_MKAD,
                HomePageLocators.ACCORD_BODY_MKAD
            )
        ]
    )
    @allure.title("Проверка раскрытия ответа на вопрос")
    @allure.description("Проверяем, что при нажатии на вопрос появляется соответствующий ответ")
    def test_faq_question_opens_answer(self, driver, question_locator, answer_locator):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.scroll_to_element(HomePageLocators.TOPIC_QUESTIONS)
        home_page.click_question(question_locator)
        answer = home_page.get_question_answer(answer_locator)
        
        assert answer != ''
        assert home_page.find_element_with_wait(answer_locator).is_displayed()