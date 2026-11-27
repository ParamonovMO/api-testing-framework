# API Testing Framework

Автоматизированные тесты открытого REST API на **Python + pytest + requests** с валидацией JSON-схемами, отчётами **Allure** и прогоном в **GitHub Actions**.

Тестируемое API: [JSONPlaceholder](https://jsonplaceholder.typicode.com) — публичный фейковый REST API для прототипов.

## Стек

| Слой          | Технологии                                            |
|---------------|-------------------------------------------------------|
| HTTP-клиент   | requests (сессия, таймауты, обёртка над запросами)     |
| Тесты         | pytest (параметризация, фикстуры)                     |
| Валидация     | jsonschema — контрактные проверки структуры ответов   |
| Отчётность    | Allure (шаги, вложения с полным логом HTTP-запросов)  |
| CI            | GitHub Actions: прогон → Allure-отчёт в артефактах    |

## Покрытие

- `GET /posts` — код ответа, объём выборки, валидация каждого элемента схемой
- `GET /posts/{id}` — параметризованная проверка id и структуры (1, 55, 100)
- `GET /posts/{id}` с несуществующим id — 404 и пустой объект
- `POST /posts` — 201, эхо отправленных данных, присвоение нового id
- `PUT /posts/1`, `PATCH /posts/1` — обновление полей
- `DELETE /posts/1` — код 200
- `GET /users` — 10 пользователей, контрактная валидация схемы
- `GET /users/{id}` — email, адрес, компания
- Негативные сценарии на 404

## Запуск локально

```bash
pip install -r requirements.txt

pytest tests --alluredir=allure-results
allure serve allure-results
```

## Структура

```
├── api/client.py           # HTTP-клиент: base_url, таймауты, логирование запросов в Allure
├── schemas/                # JSON-схемы контрактов API (post, user)
├── tests/                  # тесты и фикстуры (conftest.py)
├── config/settings.py      # базовый URL и таймаут (переопределяется через API_BASE_URL)
└── .github/workflows/      # CI: прогон и Allure-отчёт
```
