# Zentist Autotests

UI-автотесты на Python 3.13, Playwright и pytest. Стенд по умолчанию: [the-internet.herokuapp.com](https://the-internet.herokuapp.com).

## Установка

```bash
pip install -r requirements.txt
playwright install
```

Команду `playwright install` (или `playwright install chromium`) нужно выполнять **тем же интерпретатором Python**, которым запускаете pytest — браузеры кладутся в кэш (на macOS: `~/Library/Caches/ms-playwright/`). Если тесты падают с ошибкой `Executable doesn't exist at ...`, установите нужные браузеры: `python3 -m playwright install chromium` (по умолчанию), для запуска во всех браузерах — `python3 -m playwright install` (chromium, firefox, webkit).

Рекомендуется виртуальное окружение (venv).

## Настройка

Скопируйте `.env.example` в `.env` и при необходимости измените переменные:

- **BASE_URL** — адрес стенда без завершающего слэша (по умолчанию `https://the-internet.herokuapp.com`).
- **LOGIN**, **PASSWORD** — креды для логина (значения по умолчанию см. в `.env.example`).

В CI задавайте переменные окружения (например `BASE_URL`, `LOGIN`, `PASSWORD`).

### Как сейчас настроено (pytest.ini и плагин Playwright)

- **Браузер:** всегда задаём явно через CLI. Основная команда — `pytest --browser chromium` (Chromium), для других браузеров — `pytest --browser firefox` или `pytest --browser webkit`. В `addopts` флага `--browser` нет, чтобы не мешать переопределению через CLI.
- **Allure:** результаты каждого прогона пишутся в `allure-results` (`--alluredir=allure-results` в addopts).
- **Видео и скриншоты при падении:** включены через addopts: `--video retain-on-failure` и `--screenshot only-on-failure`. Артефакты сохраняются в каталог по опции `--output` (по умолчанию `test-results`).

## Запуск тестов

При каждом запуске результаты пишутся в `allure-results` (см. раздел Allure-отчёт).

- Все тесты (Chromium):  
  `pytest --browser chromium`
- Параллельно (Chromium):  
  `pytest -n auto --browser chromium`
- Только smoke (Chromium):  
  `pytest --browser chromium -m smoke`
- Только regression (Chromium):  
  `pytest --browser chromium -m regression`
- Комбинации (Chromium):  
  `pytest --browser chromium -m "smoke and regression"` или `pytest --browser chromium -m "smoke or regression"`
- В другом браузере:  
  `pytest --browser firefox` или `pytest --browser webkit`
- **Во всех браузерах** (chromium, firefox, webkit):  
  `pytest --browser chromium --browser firefox --browser webkit`  
  С параллельным запуском:  
  `pytest -n auto --browser chromium --browser firefox --browser webkit`
- С видимым окном браузера:  
  `pytest --browser chromium --headed`

## Линтер

Используется [Ruff](https://docs.astral.sh/ruff/) с одним правилом: **F401** (неиспользуемые импорты).

- Проверка: `ruff check . --select F401`
- В CI линтер запускается в шаге **Lint** перед тестами.

## Headless и браузер

- Тесты по умолчанию запускаются в **headless**-режиме (браузер без окна). Чтобы запустить с видимым окном: `pytest --browser chromium --headed`.
- **Браузер** всегда задаётся явно флагом `--browser ...` в команде запуска. Основной сценарий: `pytest --browser chromium`; для Firefox/WebKit: `pytest --browser firefox` или `pytest --browser webkit`.

## Allure-отчёт

Результаты при каждом запуске pytest **добавляются** в каталог `allure-results` (настроено в `pytest.ini`). Allure не очищает его сам, поэтому в отчёте могут быть и старые прогоны.

**Чтобы отчёт показывал только последний запуск** — перед тестами удалите каталог:

```bash
rm -rf allure-results
pytest --browser firefox
allure serve allure-results
```

1. **Открыть отчёт** — нужен Allure CLI:
   - **macOS (Homebrew):** `brew install allure`
   - Или скачать: [Allure 2.x](https://github.com/allure-framework/allure2/releases) и добавить `bin` в PATH.

   Затем из корня проекта:

   ```bash
   allure serve allure-results
   ```

   Откроется браузер с HTML-отчётом (шаги, скриншоты при падениях и т.д.).

   Если команда `allure` не найдена — установите Allure CLI по шагам выше.  
   Альтернатива: `python open_allure_report.py` (скрипт выведет подсказку, если Allure не установлен).

## Запуск в Docker

Образ не включает Chromium из базового слоя — браузер и число потоков задаются в команде запуска (в Dockerfile их нет). Примонтируйте каталог с результатами — после прогона отчёт открывайте одной командой на хосте.

```bash
docker build -t zentist-autotests .
docker run --rm --env-file .env \
  -v "$(pwd)/allure-results:/app/allure-results" \
  zentist-autotests pytest -n 4 --browser chromium
```

**Открыть отчёт** — на хосте выполните (нужен Allure CLI: `brew install allure`):

```bash
allure serve allure-results
```

Браузер откроется сам, отдельный сервер поднимать не нужно.

С параллельным запуском:

```bash
docker run --rm --env-file .env \
  -v "$(pwd)/allure-results:/app/allure-results" \
  zentist-autotests pytest -n 4 --browser chromium
```

`--rm` — удалить контейнер после выхода; `--env-file .env` — подставить переменные (BASE_URL, LOGIN, PASSWORD и др.) из файла `.env`.

**Параллельность:** в примерах выше тесты запускаются в 4 потока (`-n 4`, pytest-xdist). Чтобы изменить число воркеров, замените `-n 4` на `-n 2`, `-n auto` (по числу CPU) и т.д. Сколько CPU видит контейнер: `docker run --rm zentist-autotests nproc`.

По тегу:

```bash
docker run --rm --env-file .env \
  -v "$(pwd)/allure-results:/app/allure-results" \
  zentist-autotests pytest -n 4 --browser chromium -m smoke
```

Без сохранения результатов на хосте:

```bash
docker run --rm --env-file .env zentist-autotests pytest -n 4 --browser chromium
```

Переменные окружения можно передать явно:

```bash
docker run --rm -e BASE_URL=https://example.com -e LOGIN=your_login -e PASSWORD=your_password -v "$(pwd)/allure-results:/app/allure-results" zentist-autotests pytest -n 4 --browser chromium
```

## CI

В CI задавайте переменные окружения (BASE_URL, LOGIN, PASSWORD). Браузер задаётся через `pytest --browser ...` в команде запуска или через addopts в конфиге. Пошаговая настройка GitHub Actions описана в [docs/GITHUB_WORKFLOW_SETUP.md](docs/GITHUB_WORKFLOW_SETUP.md).

## Структура проекта

- `config/settings.py` — настройки из env
- `conftest.py` — фикстуры (page, base_url, credentials, authenticated_page)
- `pages/` — Page Object (main, login, secure)
- `tests/` — тесты (test_main.py, test_auth.py)
