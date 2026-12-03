# API-автотесты JSONPlaceholder

Набор проверок публичного REST API на Python, pytest и requests. Тесты сверяют HTTP-коды, значения полей и структуру ответов по JSON Schema.

## Покрытие

| Область | Проверки |
| --- | --- |
| Посты | Список, чтение по нескольким ID, создание, полное и частичное обновление, удаление. |
| Пользователи | Список и чтение по ID, включая поля email, адреса и компании. |
| Негативные сценарии | Для отсутствующих поста и пользователя проверяются HTTP 404 и пустой JSON-объект. |

JSONPlaceholder имитирует операции записи. Сценарии POST, PUT, PATCH и DELETE проверяют ответ на запрос. Изменения на стенде не сохраняются.

## Локальный запуск

Рекомендуется Python 3.12, как в CI. Из корня репозитория в виртуальном окружении выполните следующие команды.

```bash
python -m pip install -r requirements.txt
python -m pytest tests --alluredir=allure-results
```

Для просмотра отчёта запустите `allure serve allure-results` с установленным Allure CLI. В [настройках](config/settings.py) указан URL JSONPlaceholder. Его можно заменить через `API_BASE_URL`, если стенд совместим с ожидаемыми схемами и тестовыми данными.

## Код и отчётность

- [api/client.py](api/client.py) — HTTP-клиент с общей сессией и таймаутом. Шаг Allure содержит метод и путь, вложение — URL, статус и тело ответа.
- [schemas](schemas) и [tests](tests) — схемы ответов, параметризованные тесты и фикстуры.
- [GitHub Actions](https://github.com/ParamonovMO/api-testing-framework/actions/workflows/tests.yml) — прогоны при push в `main`, pull request и по ручному запуску. HTML-отчёт загружается как артефакт `allure-report`.
