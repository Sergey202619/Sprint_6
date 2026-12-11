
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    TOP_ORDER_BUTTON = [By.XPATH, "//button[@class='Button_Button__ra12g']"]
    LOWER_ORDER_BUTTON = [By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM')]"]
    COOKIE_ACCEPT = [By.XPATH, "//button[normalize-space()='да все привыкли']"]
    LOGO_YANDEX = [By.XPATH, "//a[@href = '//yandex.ru']"]
    BLOCK_LIST = [By.XPATH, "//div[contains(text(),'Вопросы о важном')]"]
    

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def accept_cookies(self):
        self.wait.until(EC.element_to_be_clickable(self.COOKIE_ACCEPT)).click()

    def find_element_with_wait(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_order_button(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def wait_url(self, url):
        self.wait.until(EC.url_contains(url))
        return True

   
        