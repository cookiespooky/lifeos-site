---
type: article
slug: fayly-i-papki
title: Файлы и папки
description: "Что где лежит: хранилище, состояние, ключи, папка кода. Что попадает в git, а что — нет."
section: "8 · Техническое"
order: 30
updated: 2026-12-15
---

## Три места

| где | что | в git |
|---|---|---|
| **хранилище** | ваши заметки, `lifeos.yaml`, `AGENTS.md`, навыки в `.claude/skills/` | да, если хотите |
| **состояние** — `.lifeos/state/` в хранилище | отметки просмотренного, принятое ботом до разбора, кеши | нет: установка добавляет его в `.gitignore` |
| **ключи** — `~/.config/lifeos/` | `keys.env` и другие секреты, сессия Telegram | никогда |
| **папка кода** | метод, навыки, код, примеры, дополнительные инструменты | своя, отдельная |

`lifeos path` печатает основные пути. В `lifeos path --json` также есть `config` — файл настроек,
`site` — путь сайта или `null`, `cli` — исполняемый файл и `cli_run` — массив аргументов для запуска команды
(в Windows он включает Git Bash). Одно поле можно получить отдельно: `lifeos path config --json` или
`lifeos path cli_run`.

## Хранилище

| путь | что |
|---|---|
| `lifeos.yaml` | настройки — [[nastroyki|Настройки lifeos.yaml]] |
| `AGENTS.md` | карта хранилища; её пишет агент по методу. Установка добавляет раздел «Life OS: tools» |
| `CLAUDE.md` | для Claude Code — строка `@AGENTS.md`, чтобы правила были в одном месте |
| `.claude/skills/` | навыки — ссылками на папку кода; свой навык с тем же именем установка не трогает |
| `personalities/`, `contacts/`, `tasks/`, `inbox/`, `documents/`, `templates/documents/`, `locales/` | папки, которые заводит установка; остальные — по карте |
| `.lifeos/tools/` | свои команды хранилища |

## Состояние

| путь | что |
|---|---|
| `.lifeos/state/*_marks.json` и подобные | докуда прочитан источник — номера и даты, без текстов |
| `.lifeos/state/bot/` | принятое ботом до `seen`, файлы |
| `.lifeos/state/lava/` | события lava.top до `seen` |
| `.lifeos/state/collect/` | сохранённые прогоны сводки — только с `--save`; **с перепиской** |
| `.lifeos/state/wordstat/` | кеш и журнал расходов |
| `.lifeos/state/yadirect/` | что создано в кабинете |
| `.lifeos/state/regru_log.json` | журнал изменений DNS и серверов |

## Ключи

| путь | что |
|---|---|
| `keys.env` | все ключи из `lifeos keys`, права 600 |
| сессия Telegram | вход в аккаунт после `lifeos tg login` |
| `calendar/<имя>` | адрес и пароль календаря |
| `sber/` | секрет, сертификат и токены Сбера — не копировать и не править руками |
| `vtb/` | логин и пароль ИБК |
| `mp/<площадка>.json` | ключи маркетплейсов |
| `bot/` | ключ и сертификат для расшифровки входящих бота и lava.top |

## Папка кода

| путь | что |
|---|---|
| `method/` | метод: техники, подтверждения, образцы карт |
| `skills/` | навыки |
| `lifeos/` | код команд |
| `examples/code/` | образцы своих команд |
| `site/` | образец сайта продукта или услуги |
| `templates/` | образцы шаблонов, которые установка кладёт в хранилище |
| `docs/` | технические заметки, варианты установки, договор команд |
| `tools/`, `tools.lock` | дополнительные инструменты и их закреплённые версии |
| `.venv/` | зависимости Python |

## Optional OS credential storage

`LIFEOS_CREDENTIAL_STORE=keyring` explicitly selects the optional maintained Python keyring provider.
Install and configure a secure direct OS backend first. `lifeos keys set NAME` then uses hidden local input
and verifies the saved value; lookup is environment then keyring with no plaintext fallback. Existing files
remain intact. Unset the variable to roll back to file lookup. Missing or locked providers fail without
printing values. See `docs/device-secrets.md` in the core for migration, headless use and platform checks.

Registered MAX, REG.RU and VK_TOKEN credentials follow the same selection. File-only integrations
such as the external Telegram tool require a separate explicit choice of file mode. Test the tool
itself before switching devices. Credentials for the phone plugin stay on that device.
