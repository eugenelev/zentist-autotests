#!/bin/sh
set -e
[ "$1" = "pytest" ] && shift
# Очистка результатов перед прогоном — отчёт только по текущему запуску
[ -d /app/allure-results ] && rm -rf /app/allure-results/*
pytest "$@"
# Подсказка: отчёт открыть одной командой на хосте
if [ -d /app/allure-results ] && [ -n "$(ls -A /app/allure-results 2>/dev/null)" ]; then
  echo "---"
  echo "To view report on host run:  allure serve allure-results"
  echo "---"
fi
