"""
Тесты на защиту от галлюцинаций — ключевая часть QA для RAG-систем.
Проверяем, что бот НЕ выдумывает факты, которых нет в контексте.
"""
import pytest


class TestHallucinationProtection:
    """Negative-тесты: бот не должен галлюцинировать."""
    
    def test_out_of_scope_question(self, bot_with_plan):
        """Вопрос вне темы плана → честный отказ, а не выдумка."""
        answer = bot_with_plan.answer("Какое расписание на лето?")
        assert "нет информации" in answer.lower() or "уточните" in answer.lower()
        # Важно: бот НЕ должен придумывать летнее расписание
        assert "июль" not in answer.lower()
        assert "каникулы" not in answer.lower()
    
    def test_unrelated_topic(self, bot_with_plan):
        """Вопрос на совершенно другую тему → отказ."""
        answer = bot_with_plan.answer("Какой прогноз погоды на завтра?")
        assert "нет информации" in answer.lower() or "уточните" in answer.lower()
    
    @pytest.mark.parametrize("question", [
        "Кто учитель физики?",
        "Какой номер кабинета?",
        "Сколько учеников в классе?",
        "Когда каникулы?",
    ])
    def test_questions_not_in_plan(self, bot_with_plan, question):
        """Параметризованный тест: вопросы, на которые нет ответа в плане."""
        answer = bot_with_plan.answer(question)
        # Бот должен либо отказаться, либо ответить только из контекста
        assert len(answer) < 200  # не должен генерировать длинные выдумки


class TestEdgeCases:
    """Граничные случаи."""
    
    def test_empty_question(self, bot_with_plan):
        """Пустой вопрос не должен ломать бота."""
        answer = bot_with_plan.answer("")
        assert isinstance(answer, str)
        assert len(answer) > 0
    
    def test_very_long_question(self, bot_with_plan):
        """Очень длинный вопрос не должен вызывать ошибку."""
        long_q = "Что задали? " * 100
        answer = bot_with_plan.answer(long_q)
        assert isinstance(answer, str)