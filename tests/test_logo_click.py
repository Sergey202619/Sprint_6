
import allure
from selenium.webdriver.support import expected_conditions as EC 
from pages.base_page import BasePage 
from pages.one_order_page import ClientAddressOrderPage
from data import BASE_URL, DZEN_URL
from selenium.webdriver.support.ui import WebDriverWait 

class TestLogoClick():

    @allure.title('Проверка перехода на главную страницу кликом по логотипу "Самокат"')
    def test_click_logo_scooter(self, driver):
        page_base = BasePage(driver)
        page_base.click_order_button(BasePage.TOP_ORDER_BUTTON)
        page_order = ClientAddressOrderPage(driver)
        assert page_order.find_element_with_wait(ClientAddressOrderPage.BUTTON_NEXT).is_displayed()
        
        page_order.click_order_button(ClientAddressOrderPage.LOGO_SCOOTER)

        assert BASE_URL in driver.current_url

    @allure.title('Проверка перехода на главную страницу Дзена кликом по логотипу "Яндекс"')
    def test_click_logo_yandex(self, driver):
        page_base = BasePage(driver)
        page_base.click_order_button(BasePage.LOGO_YANDEX)

        driver.switch_to.window(driver.window_handles[-1])
        page_base.wait_url(DZEN_URL) 
        assert DZEN_URL in driver.current_url 
    

