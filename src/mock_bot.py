"""
Мок-реализация RAG-бота для демонстрации подходов к тестированию.
В реальной системе здесь будет LangChain + векторная БД + LLM API.
"""

class SmartSchoolBot:
    """Умное справочное бюро — RAG-бот для родительских чатов."""
    
    def __init__(self, context: str = ""):
        self.context = context
    
    def load_context(self, plan_text: str) -> None:
        """Загружает план учителя как контекст для ответов."""
        self.context = plan_text
    
    def answer(self, question: str) -> str:
        """
        Отвечает на вопрос строго в рамках загруженного контекста.
        Если контекст пуст или ответ не найден — возвращает fallback.
        """
        if not self.context or not self.context.strip():
            return "Уточните, пожалуйста, у учителя."
        
        question_lower = question.lower()
        context_lower = self.context.lower()
        
        # Словарь ключевых слов для поиска
        keywords_map = {
            "математик": ["математик", "математика"],
            "русск": ["русск", "русский язык"],
            "родительск собран": ["родительск", "собрани"],
            "форма одежд": ["форма", "одежд", "парадн"],
            "контрольн": ["контрольн", "контрольная"],
            "домашн": ["домашн", "зада"],
            "физкультур": ["физкультур", "физкультура"],
        }
        
        # Ищем совпадения в контексте
        found_info = []
        
        # Разбиваем контекст на предложения/строки
        context_lines = [line.strip() for line in self.context.split('\n') if line.strip()]
        
        for line in context_lines:
            line_lower = line.lower()
            # Проверяем, есть ли пересечение с вопросом
            for key, keywords in keywords_map.items():
                if any(kw in question_lower for kw in keywords):
                    # Если ключевое слово из вопроса есть в строке контекста
                    if any(kw in line_lower for kw in keywords):
                        found_info.append(line)
                        break
        
        # Если нашли информацию — возвращаем её
        if found_info:
            return "Согласно плану: " + "; ".join(found_info)
        
        # Проверяем более простой поиск по словам
        question_words = set(question_lower.split())
        context_words = set(context_lower.split())
        
        # Ищем пересечение хотя бы в 2 слова
        overlap = question_words & context_words
        if len(overlap) >= 2 and len(overlap) < 10:  # чтобы не считались стоп-слова
            return "Согласно плану: " + self.context.strip()
        
        # Если вопрос вне контекста — честный отказ (защита от галлюцинаций)
        return "В загруженном плане нет информации по этому вопросу. Уточните у учителя."