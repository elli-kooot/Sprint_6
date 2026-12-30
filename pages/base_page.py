from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
       self.driver = driver
       self.wait = WebDriverWait(driver, 30)

    # найти элемент
    def find_element_with_wait(self, locator):
       return self.wait.until(EC.visibility_of_element_located(locator))

    # кликнуть на элемент
    def click_element_with_wait(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    # ввод текста
    def send_keys_to_element(self, locator, keys):
       element = self.find_element_with_wait(locator)
       element.clear()
       element.send_keys(keys)

    # получить текст элемента
    def get_text_from_element(self, locator):
       return self.find_element_with_wait(locator).text

    # проскролить до элемента
    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    # Ожидание открытия новой вкладки
    def wait_for_new_window(self, current_windows):
        self.wait.until(EC.new_window_is_opened(current_windows))
   
    # проверить url
#    def is_url_opened(self, url):
#       try:
#           self.wait.until(EC.url_to_be(url))
#           return True
#       except TimeoutException:
#           return False