---
name: Run Pipeline
description: Запустить мультиагентный пайплайн анализа литературы и проверить логи
---

## Workflow
1. Проверить, что `.env` существует и в нём `API_KEY` (см. `.env.example`). Если нет — создать из `.env.example` и попросить пользователя вписать ключ.
2. `pip install -r requirements.txt` (если зависимости не установлены).
3. `cd src && python orchestrator.py` (или `make run`).
4. Проверить, что `logs/` содержит `critic_results.md`, `structured_results.json`, `final_report.md`.
5. Отчёт и ошибки передать в чат; при ошибке — указать файл и причину.

Только чтение корпуса `data/articles/`; не изменять `data/` без запроса.
