# API Tests — testboard.avito.com

Учебный проект для практики API-автотестов на Python + pytest.  

## Стек

- Python 3.12+
- pytest
- requests
- pydantic + pydantic-settings
- allure-pytest

## Структура проекта

api-tests/
├── clients/                    # HTTP-клиенты — обёртки над requests
│ ├── http_client.py            # Базовый HTTPClient (Session + allure steps)
│ ├── builder.py                # get_http_client() — сборка клиента с токеном
│ ├── auth_client.py            # /auth/login, /auth/register, /auth/logout
│ ├── advertisements_client.py  # CRUD /advertisement, /advertisements
│ └── photos_client.py          # /advertisements/{id}/photos
├── models/                     # Pydantic-модели request/response
│ ├── auth.py
│ ├── advertisements.py
│ └── photos.py
├── managers/                   # Бизнес-логика поверх клиентов
│ ├── auth_manager.py
│ └── advertisements_manager.py
├── utils/
│ ├── assertions/               # Переиспользуемые проверки ответов
│ │ ├── auth.py
│ │ └── advertisements.py
│ ├── constants/
│ │ └── routes.py               # APIRoutes enum
│ ├── fixtures/                 # Фикстуры по сущностям
│ │ ├── auth.py
│ │ └── advertisements.py
│ ├── fakers.py                 # Генераторы случайных данных
│ ├── logger.py
│ └── file_helper.py
├── tests/
│ ├── conftest.py               # pytest_plugins
│ ├── testdata/                 # Тестовые файлы (фото и т.д.)
│ │ └── test_photo.png
│ └── scenarios/
│ ├── test_advertisements.py
│ └── test_my_advertisements.py
├── settings.py                 # Конфиг через pydantic-settings
├── .env                        # Дефолтные переменные (коммитится)
├── pytest.ini
└── requirements.txt

## Переменные окружения

Для локального оверрайда необходимо создать файл `.env.override` в корне проекта.

## Локальный запуск

```bash
python3 -m venv .venv

.venv/bin/activate

pip install -r requirements.txt

pytest
```
