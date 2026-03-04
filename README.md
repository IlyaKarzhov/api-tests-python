# API Tests — testboard.avito.com

Автотесты для REST API учебного проекта [TestBoard](https://testboard.avito.com) — маркетплейса объявлений.  
Проект написан в рамках практики AQA на Python, покрывает основные CRUD-сценарии через слоистую архитектуру

## Стек

- Python 3.12+
- pytest
- requests
- pydantic + pydantic-settings
- allure-pytest
- Faker

## Архитектура

Проект построен на трёхслойной архитектуре:

- **clients** — низкоуровневые HTTP-обёртки над `requests`, возвращают `Response`
- **managers** — бизнес-логика поверх клиентов, возвращают Pydantic-модели
- **tests** — сценарии, работают только через менеджеры и assertion helpers

## Структура проекта

```
api-tests/
├── clients/                        # HTTP-клиенты — обёртки над requests
│   ├── http_client.py              # Базовый HTTPClient (Session + allure steps)
│   ├── builder.py                  # get_http_client() — сборка клиента с токеном
│   ├── auth_client.py              # /auth/login, /auth/register, /auth/logout
│   ├── advertisements_client.py    # CRUD /advertisement, /advertisements
│   └── photos_client.py            # /advertisements/{id}/photos
├── models/                         # Pydantic-модели request/response
│   ├── auth.py
│   ├── advertisements.py
│   └── photos.py
├── managers/                       # Бизнес-логика поверх клиентов
│   ├── auth_manager.py
│   ├── advertisements_manager.py
│   └── photos_manager.py
├── utils/
│   ├── assertions/                 # Переиспользуемые проверки ответов
│   │   ├── auth.py
│   │   └── advertisements.py
│   ├── constants/
│   │   └── routes.py               # APIRoutes enum
│   ├── fixtures/                   # Фикстуры по сущностям
│   │   ├── auth.py
│   │   └── advertisements.py
│   ├── fakers.py                   # Генераторы случайных данных
│   ├── logger.py
│   └── file_helper.py
├── tests/
│   ├── conftest.py                 # pytest_plugins
│   ├── testdata/                   # Тестовые файлы (фото и т.д.)
│   │   └── test_photo.png
│   └── scenarios/
│       ├── test_advertisements.py
│       └── test_my_advertisements.py
├── settings.py                     # Конфиг через pydantic-settings
├── .env                            # Дефолтные переменные
├── pytest.ini
└── requirements.txt
```

## Переменные окружения

Проект использует `.env` для дефолтных значений. Для локального оверрайда создайте файл `.env.override` в корне проекта:

```env
BASE_URL="https://testboard.avito.com/api/v1"
TEST_USER.EMAIL="your@email.com"
TEST_USER.PASSWORD="yourpassword"
```

## Локальный запуск

```bash
# Создать виртуальное окружение
python3 -m venv .venv

# Активировать (macOS/Linux)
source .venv/bin/activate

# Активировать (Windows)
.venv\Scripts\Activate.ps1

# Установить зависимости
pip install -r requirements.txt

# Запустить тесты
pytest
```

## Allure отчёт

После запуска тестов результаты сохраняются в папку `allure-results/`.

```bash
# Открыть интерактивный отчёт в браузере
allure serve allure-results

# Или сгенерировать статичный HTML-отчёт
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Установка Allure CLI:

```bash
# macOS — инструкция по установке https://brew.sh/
brew install allure

# Windows (через Scoop) — инструкция по установке https://scoop.sh/
scoop install allure
```

## Покрытие

**Объявления (`/advertisement`)**
- Создание с полными данными и только с обязательными полями
- Получение по ID, запрос с невалидным ID
- Частичное и полное обновление
- Удаление с последующей проверкой недоступности

**Список объявлений (`/advertisements`, `/my/advertisements`)**
- Список возвращает items и корректный total
- Созданное объявление появляется в «моих»
- Удалённое объявление исчезает из «моих»
