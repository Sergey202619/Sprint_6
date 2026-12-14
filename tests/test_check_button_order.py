import allure
from pages.base_page import BasePage 
from pages.one_order_page import ClientAddressOrderPage


class TestButtonOrder():
    @allure.title('Проверка перехода на форму закза через кнопку "Заказать" расположенную в верхней части страницы')
    def test_check_button_order_top(self, driver):
        page_base = BasePage(driver)
        page_base.click_order_button(BasePage.TOP_ORDER_BUTTON)
        
        assert page_base.find_element_with_wait(ClientAddressOrderPage.BUTTON_NEXT).is_displayed()

    @allure.title('Проверка перехода на форму закза через кнопку "Заказать" расположенную в нижней части страницы')
    def test_check_button_order_lower(self, driver):
        page_base = BasePage(driver)
        page_base.click_order_button(BasePage.LOWER_ORDER_BUTTON)
        
        assert page_base.find_element_with_wait(ClientAddressOrderPage.BUTTON_NEXT).is_displayed()
        
        
