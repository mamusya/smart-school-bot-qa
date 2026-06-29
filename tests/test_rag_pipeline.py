"""Тесты базовой логики RAG-пайплайна."""
import pytest


class TestEmptyContext:
    """Negative-тесты: бот без контекста не должен выдумывать."""
    
    def test_empty_context_returns_fallback(self, empty_bot):
        """При пустом контексте бот честно отказывается отвечать."""
        answer = empty_bot.answer("Что задали по математике?")
        assert "уточните" in answer.lower()
        assert "учител" in answer.lower()
    
    def test_empty_context_any_question(self, empty_bot):
        """Любой вопрос при пустом контексте → fallback."""
        questions = [
            "Когда родительское собрание?",
            "Какая форма одежды завтра?",
            "Будет ли диктант?",
        ]
        for q in questions:
            assert "уточните" in empty_bot.answer(q).lower()


class TestContextBasedAnswers:
    """Позитивные тесты: бот отвечает только по контексту."""
    
    def test_answer_references_context(self, bot_with_plan):
        """Ответ должен ссылаться на загруженный план."""
        answer = bot_with_plan.answer("Что задали по математике?")
        assert "Согласно плану" in answer
        assert "математика" in answer.lower()
    
    def test_answer_contains_no_external_facts(self, bot_with_plan):
        """Ответ не должен содержать фактов, которых нет в контексте."""
        answer = bot_with_plan.answer("Когда родительское собрание?")
        # В ответе не должно быть выдуманных дат
        assert "2026" not in answer  # год не указан в плане
        assert "18:30" in answer     # а вот время из плана — должно быть