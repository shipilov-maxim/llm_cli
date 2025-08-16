# LLM CLI сервис

Сервис для ответов на вопросы клиентов на основе материалов сайта **eora.ru** с использованием OpenAI API.  
Реализован вариант со ссылками на источники прямо в тексте.

---

## Возможности
- Проверка списка ссылок (валидные / битые)  
- Парсинг рабочих ссылок и сохранение текстов  
- Индексация текстов в FAISS  
- Поиск релевантных источников (RAG)  
- Ответ с inline-ссылками вида `[1]`, `[2]`  
- CLI-интерфейс для общения  

---

## Установка
```bash
git clone https://github.com/shipilov-maxim/llm_cli
cd llm_cli
pip install -r requirements.txt
```
## Скопируйте .env.sample → .env и укажите свой OpenAI API-ключ:

```env
OPENAI_API_KEY=ваш_ключ
BASE_URL=https://eora.ru
```
## Использование
1. Подготовка ссылок
В файл links.txt добавьте список всех страниц с кейсами:

```txt
https://eora.ru/cases/promyshlennaya-bezopasnost
https://eora.ru/cases/lamoda-systema-segmentacii-i-poiska-po-pohozhey-odezhde
...
```
2. Проверка ссылок
Запустите проверку:

```bash
python check_links.py
```

После этого появятся:

- valid_links.txt — рабочие ссылки

- invalid_links.txt — битые ссылки

3. Парсинг материалов
```bash
python parser.py
```
Результат: все тексты соберутся в data/sources.json
(сырые версии страниц будут в data/raw/).

4. Построение индекса
```python
from retriever import build_index
build_index()
```
Индекс сохранится в data/embeddings.faiss.

5. Задаём вопросы через CLI
```bash
python main.py "Что вы можете сделать для ритейлеров?"
```
Пример ответа:

```less
Например, мы делали бота для HR для Магнита [12], а ещё поиск по картинкам для KazanExpress [25]

Источники:
[12]: https://eora.ru/cases/chat-boty/hr-bot-dlya-magnit-kotoriy-priglashaet-na-sobesedovanie
[25]: https://eora.ru/cases/kazanexpress-poisk-tovarov-po-foto
```