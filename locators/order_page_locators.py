from selenium.webdriver.common.by import By

class OrderPageLocators:
    # первая форма - ввод данных
    FIELD_FNAME=(By.XPATH, "//input[@placeholder='* Имя']") # поле ввода имени
    FIELD_SNAME=(By.XPATH, "//input[@placeholder='* Фамилия']") # поле ввода фамилии
    FIELD_ADDRESS=(By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']") # поле ввода адреса
    FIELD_METRO=(By.CLASS_NAME, "select-search__input") # поле ввода метро
#    SELECTOR_METRO_INACTIV=(By.XPATH, "//div[@class='select-search']") # селектор выбора метро нективен
#    SELECTOR_METRO_ACTIV=(By.XPATH, "//div[@class='select-search has-focus']") # селектор выбора метро активен

    FIELD_PHONE=(By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']") # поле ввода телефона

    BUTTON_NEXT=(By.XPATH, "//button[text()='Далее']") # кнопка далее

    # вторая форма - детали заказа
    DATE_PIKER=(By.XPATH, "//input[@placeholder='* Когда привезти самокат']") # поле выбора даты
    FIELD_RENT_CLOSE=(By.XPATH, "//div[@class='Dropdown-root']") # поле Срок аренды пустое 
    FIELD_RENT_OPEN=(By.XPATH, "//div[@class='Dropdown-root is-open']") # поле Срок аренды после открытия селектора
    MENU_RENT=(By.XPATH, "//div[@class='Dropdown-menu']") # список доступных сроков аренды

    RENT_1DAY=(By.XPATH, "//div[text()='сутки']") # срок аренды сутки
    RENT_2DAYS=(By.XPATH, "//div[text()='двое суток']") # срок аренды 2 суток
    RENT_3DAYS=(By.XPATH, "//div[text()='трое суток']") # срок аренды 3 суток
    RENT_4DAYS=(By.XPATH, "//div[text()='четверо суток']") # срок аренды 4 суток
    RENT_5DAYS=(By.XPATH, "//div[text()='пятеро суток']") # срок аренды 5 суток
    RENT_6DAYS=(By.XPATH, "//div[text()='шестеро суток']") # срок аренды 6 суток
    RENT_7DAYS=(By.XPATH, "//div[text()='семеро суток']") # срок аренды 7 суток

    CHECKBOX_COLOR_INACTIVE=(By.XPATH, "//div[@class='Order_Checkboxes__3lWSI']") # чекбок без выборанного цвета
    CHECKBOX_COLOR_ACTIVE=(By.XPATH, "//div[contains(@class, 'Order_FilledContainer__2MKAk')]") # чекбокс с выбранным цветом
    CHECKBOX_BLACK=(By.XPATH, "//input[@id='black']") # поле выбота цвета чёрный жемчуг
    CHECKBOX_GREY=(By.XPATH, "//input[@id='grey']") # поле выбора цвета серая безысходность

    FIELD_COMMENT=(By.XPATH, "//input[@placeholder='Комментарий для курьера']") # поле Комментарий для курьера

    BUTTON_ORDER_DOWN=(By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']") # кнопка заказать под формой Про аренду
    BUTTON_BACK=(By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM') and text()='Назад']") # кнопка Назад под формой Про аренду

    # окно подтверждения заказа
    DIALOG_WINDOW=(By.XPATH, "//div[@class='Order_Modal__YZ-d3']") # окно подтвержения ли отмены заказа
    BUTTON_YES=(By.XPATH, "//button[text()='Да']") # кнопка Да
    BUTTON_NO=(By.XPATH, "//button[text()='Нет']")# кнопка Нет

    # окно с результатом оформления заказа
    SUCCESS_MESSAGE = (By.XPATH, "//*[contains(text(), 'Заказ оформлен')]")