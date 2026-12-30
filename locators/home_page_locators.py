from selenium.webdriver.common.by import By

class HomePageLocators:
    BUTTON_ORDER=(By.XPATH, "//button[text()='Заказать']") # кнопка Заказать на главной странице
    TOPIC_QUESTIONS=(By.XPATH, "//div[text()='Вопросы о важном']") # заголовок Вопросы о важном
  
    ACCORDION_HOWMUCH=(By.XPATH, "(//div[contains(@class, 'accordion__button')])[1]") # аккордион Сколько это стоит? И как оплатить?
    ACCORD_BODY_HOWMUCH=(By.XPATH, "(//div[contains(@class, 'accordion__panel')])[1]")
  
    ACCORDION_FEW=(By.XPATH, "(//div[contains(@class, 'accordion__button')])[2]") # аккордион Хочу сразу несколько самокатов! Так можно?
    ACCORD_BODY_FEW=(By.XPATH, "(//div[contains(@class, 'accordion__panel')])[2]")
  
    ACCORDION_RENTTIME=(By.XPATH, "(//div[contains(@class, 'accordion__button')])[3]") # аккордион Как рассчитывается время аренды?
    ACCORD_BODY_RENTTIME=(By.XPATH, "(//div[contains(@class, 'accordion__panel')])[3]")
  
    ACCORDION_TODAY=(By.XPATH, "(//div[contains(@class, 'accordion__button')])[4]") # аккордион Можно ли заказать самокат прямо на сегодня?
    ACCORD_BODY_TODAY=(By.XPATH, "(//div[contains(@class, 'accordion__panel')])[4]")
  
    ACCORDION_PROLONG=(By.XPATH, "(//div[contains(@class, 'accordion__button')])[5]") # аккордион Можно ли продлить заказ или вернуть самокат раньше?
    ACCORD_BODY_PROLONG=(By.XPATH, "(//div[contains(@class, 'accordion__panel')])[5]")
  
    ACCORDION_POWERBANK=(By.XPATH, "(//div[contains(@class, 'accordion__button')])[6]") # аккордион Вы привозите зарядку вместе с самокатом?
    ACCORD_BODY_POWERBANK=(By.XPATH, "(//div[contains(@class, 'accordion__panel')])[6]")
  
    ACCORDION_CANCELL=(By.XPATH, "(//div[contains(@class, 'accordion__button')])[7]") # аккордион Можно ли отменить заказ?
    ACCORD_BODY_CANCELL=(By.XPATH, "(//div[contains(@class, 'accordion__panel')])[7]")

    ACCORDION_MKAD=(By.XPATH, "(//div[contains(@class, 'accordion__button')])[8]") # Я живу за МКАДом, привезёте?
    ACCORD_BODY_MKAD=(By.XPATH, "(//div[contains(@class, 'accordion__panel')])[8]")

    LOGO_SAMOKAT=(By.XPATH, "//img[@alt='Scooter'] ") # логотип Самокам в шапке
    LOGO_YANDEX=(By.XPATH, "//img[@alt='Yandex'] ") # логотип Яндекс в шапке

