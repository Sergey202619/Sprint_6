
import pytest
import allure
from pages.base_page import BasePage 
from pages.one_order_page import ClientAddressOrderPage   
from pages.second_order_page import RentalPeriodOrderPage 

class TestCheckOrders():

    @pytest.mark.parametrize(
            'name, surname, telephone, address, n', 
            [('Жора','Сундуков','12345678901','г.Москва, проспект Ленина','5'),
            ('Тима','Тимуров','98765432109','г.Москва, проспект Жукова','2')]
            )
    
    @pytest.mark.parametrize(
            'date, value, colour, comment',
            [('26.12.2026','сутки','black','Привет спасибо!'),
            ('02.01.2027','трое суток','grey','Жду звонка!')]
            )
    @allure.title('Проверка заполнения формы закза и появления сообщения об успешном создании заказа')
    def test_check_orders_succesful(self, driver, name, surname, telephone, address, n, date, value, colour, comment ):
        page_base = BasePage(driver)
        page_base.click_order_button(BasePage.TOP_ORDER_BUTTON)
        forma_orders = ClientAddressOrderPage(driver)

        forma_orders.order_name_address(name, surname, telephone, address, n)
        forma_orders.click_order_button(ClientAddressOrderPage.BUTTON_NEXT)
        forma_orders = RentalPeriodOrderPage(driver)
        forma_orders.order_date_rental_period(date, value, colour, comment)
        forma_orders.click_order_button(RentalPeriodOrderPage.ORDER_BUTTON)
        forma_orders.click_order_button(RentalPeriodOrderPage.BUTTON_YES)

        assert forma_orders.find_element_with_wait(RentalPeriodOrderPage.WINDOW_SUCCESFUL_ORDER).is_displayed()
