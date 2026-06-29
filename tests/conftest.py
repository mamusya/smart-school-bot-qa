"""Общие фикстуры для тестов RAG-бота."""
import pytest
from src.mock_bot import SmartSchoolBot


@pytest.fixture
def empty_bot():
    """Бот без загруженного контекста."""
    return SmartSchoolBot()


@pytest.fixture
def bot_with_plan():
    """Бот с загруженным планом учителя на неделю."""
    bot = SmartSchoolBot()
    plan = """
    Понедельник: математика, русский язык, физкультура.
    Домашнее задание: математика — стр. 45 №3-5, русский — упр. 127.
    Родительское собрание: четверг, 18:30.
    Форма одежды: парадная в среду (линейка).
    Контрольная по математике: пятница.
    """
    bot.load_context(plan)
    return bot