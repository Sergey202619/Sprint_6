
import pytest
import allure
from pages.questions_blok_base_page import QuestionBlockPage 

class TestDropdownList:


    @pytest.mark.parametrize(
            'question, answer',
            [(QuestionBlockPage.DROPDOWN_QUESTION_0, QuestionBlockPage.DROPDOWN_ANSWER_0),
            (QuestionBlockPage.DROPDOWN_QUESTION_1, QuestionBlockPage.DROPDOWN_ANSWER_1),
            (QuestionBlockPage.DROPDOWN_QUESTION_2, QuestionBlockPage.DROPDOWN_ANSWER_2),
            (QuestionBlockPage.DROPDOWN_QUESTION_3, QuestionBlockPage.DROPDOWN_ANSWER_3),
            (QuestionBlockPage.DROPDOWN_QUESTION_4, QuestionBlockPage.DROPDOWN_ANSWER_4),
            (QuestionBlockPage.DROPDOWN_QUESTION_5, QuestionBlockPage.DROPDOWN_ANSWER_5),
            (QuestionBlockPage.DROPDOWN_QUESTION_6, QuestionBlockPage.DROPDOWN_ANSWER_6),
            (QuestionBlockPage.DROPDOWN_QUESTION_7, QuestionBlockPage.DROPDOWN_ANSWER_7)]
            )
    @allure.title("Проверка выпадающего ответа на вопрос в разделе 'Вопросы о важном'")
    def test_dropdown_question_0(self, driver, question, answer, scroll):
        block_question = QuestionBlockPage(driver)
         
        block_question.click_order_button(question)

        assert block_question.find_element_with_wait(answer).is_displayed()

   