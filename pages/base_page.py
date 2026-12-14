
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    TOP_ORDER_BUTTON = [By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[contains(text(), 'Заказать')]"]
    LOWER_ORDER_BUTTON = [By.XPATH, "//div[contains(@class, 'Home_Finish')]//button[contains(text(), 'Заказать')]"]
    COOKIE_ACCEPT = [By.XPATH, "//button[normalize-space()='да все привыкли']"]
    LOGO_YANDEX = [By.XPATH, "//a[@href = '//yandex.ru']"]
    BLOCK_LIST = [By.XPATH, "//div[contains(text(),'Вопросы о важном')]"]
    
    @allure.step('Открытие браузера')
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step('Клик по кнопке принятия cookie')
    def accept_cookies(self):
        self.wait.until(EC.element_to_be_clickable(self.COOKIE_ACCEPT)).click()

    @allure.step('Ожидание выбранного элемента')
    def find_element_with_wait(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Клик по выбранному элементу')
    def click_order_button(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step('Ожидание загрузки адреса страницы')
    def wait_url(self, url):
        self.wait.until(EC.url_contains(url))
        return True

   
        