---
type: article
slug: spravochnik-komand
title: Справочник команд
description: "Все команды lifeos этой версии: что делает каждая, что читает и пишет, основные подкоманды. Для технических читателей и агента."
section: "8 · Техническое"
order: 10
updated: 2026-12-27
---

Агенту знать команды не нужно — их вызывают навыки. Справочник для тех, кто работает руками или проверяет агента.
Каждая команда запускается из папки хранилища и отвечает на `--help`; `lifeos tools --json` даёт аргументы каждой и что
она читает, пишет и куда ходит в сеть.

## Общие правила

- `--json` — данные с английскими ключами; без него — короткая сводка на английском.
- Ошибка — в stderr с подсказкой, что передать; с `--json` — JSON с `error`, `hint`, `code`.
- Всё, что пишет, понимает `--dry-run`. Запись вне компьютера — только с явным флагом (`--yes`).
- Коды выхода: `0` — сделано; `1` — выполнено, но не удалось; `2` — неверные аргументы; `3` — отказ защиты (запись
  без флага, кончилась квота, перезапись).

## Хранилище

| команда | что делает | основное |
|---|---|---|
| `lifeos path` | где хранилище, состояние, ключи, код; ничего не пишет | `path vault`, `--json` |
| `lifeos tools` | список команд | `--all`, `--json`, `add <имя>`, `update`, `installed` |
| `lifeos keys` | какие ключи заданы и где взять; значения не показывает | `set ИМЯ`, `check ИМЯ`, `example`, `--tool`, `--stdin` |
| `lifeos note` | заметки по шаблонам и разделам хранилища | `mv`, `links`, `append --section [--dated]`, `new --template --field`, `daily [link]`, `digest` |
| `lifeos task` | задачи Obsidian Tasks в любых заметках | `list`, `find`, `add`, `done`, `cancel`, `dates`, `sweep` |
| `lifeos read` | текст из docx, xlsx, pdf, doc, rtf, txt; распознавание сканов | `--json`, `--pages`, `--lang`, `--max` |
| `lifeos docgen` | документ из заметки по правилам хранилища (инструмент `docgen`) | `--check`, `--blank`, `--html`, `--next` |
| `lifeos docgen render` | документ из шаблона и готовых полей, без хранилища | `--fields`, `--out`, `--check`, `--blank`, `--html`, `--force` |
| `lifeos component` | каталог продукта или услуги для сайта | `new`, `how`, `human`, `status`, `log`, `set`, `list`, `check`, `export` |

## Проверка, панель и копии

| команда | что делает |
|---|---|
| `lifeos doctor` | проверяет локальную установку без обращения к аккаунтам |
| `lifeos update-plan --json` | показывает готовность к обновлению |
| `lifeos workspace run` | запускает [[panel|панель в браузере]] из папки хранилища |
| `lifeos workspace check` | проверяет страницы панели |
| `lifeos backup --dry-run --json` | показывает план [[rezervnye-kopii|резервного копирования]] |
| `lifeos hub status --offline --json` | показывает локальное состояние при работе на двух компьютерах |

## Входящие

| команда | что делает | основное |
|---|---|---|
| `lifeos collect` | все подключённые источники одним JSON | `--list`, имена источников, `--match`, `--save`, `--from`, `--prune` |
| `lifeos bot` | бот для входящих (инструмент `tg-tool`) | `availability --json`, `pull`, `seen`, `status`, `say`, `send --yes`, `answer`, `keys` |
| `lifeos tg` | аккаунт Telegram, только чтение (`tg-tool`) | `login`, `--list`, `--chats`, `--chat --back`, `files`, `seen` |
| `lifeos graph` | круг общения в Telegram: имена, даты, счётчики | `collect`, `people`, `chats`, `links`, `link`, `page` |
| `lifeos mail` | почта по IMAP, только чтение | `--list`, `--back`, `--full`, `--folder`, `--box`, `files`, `move --to`, `mkdir`, `folders`, `seen` |
| `lifeos cal` | календари .ics и CalDAV, только чтение | `--days`, `--from`, `check` |
| `lifeos lava` | оплаты lava.top из зашифрованного ящика | `pull`, `seen`, `status` |

## Деньги и сервисы

| команда | что делает | основное |
|---|---|---|
| `lifeos sber` | операции Сбербизнеса, только чтение | `check`, `setup <p12>`, `token`, `accounts`, `seen`, `--from`, `--account` |
| `lifeos vtb` | локальная диагностика ВТБ Бизнеса. Чтение счетов и операций отключено | `check`, `login`, `accounts`, `seen` |
| `lifeos mp` | маркетплейсы, только чтение | `key`, `ping`, `check`, `money`, `day`, `seen`; `wb`, `ozon`, `ym`, `avito` |
| `lifeos vk` | сообщения сообщества VK | `check`, `groups`, `seen`, `--back` |
| `lifeos max` | рабочие чаты Max | `check`, `chats`, `seen`, `--back` |
| `lifeos yougile` | доска YouGile; одна запись — поручение с `--yes` | `key`, `boards`, `users`, `task`, `give`, `given`, `seen` |
| `lifeos regru` | домены, DNS, облачные серверы; запись с `--yes` | `check`, `login`, `dns`, `server`, `log` |

## Продвижение

| команда | что делает | основное |
|---|---|---|
| `lifeos wordstat` | спрос в Яндексе; платно | `top`, `dynamics`, `regions`, `batch`, `tree`, `status` |
| `lifeos yadirect` | кампания Директа черновиками; запись с `--yes` | `status`, `check`, `push`, `moderate`, `stats`, `reset`, `token`; `--sandbox` |
| `lifeos post` | очередь постов с одобрением (инструмент `autoposter`) | `check`, `run --dry-run`, `mark` |
| `lifeos threads` | статистика Threads | `summary`, `viral`, `engaged` |
| `lifeos metrics` | сводка по сайту из Яндекс Метрики и Вебмастера | `site`, `site --dry-run` |

## Учёт сделок

Команда `lifeos model` проверяет записи компании и пересчитывает страницы по её правилам.
Она требует [отдельного пакета lifeos-model](https://github.com/cookiespooky/lifeos/blob/main/docs/optional-workflows.md).
Установка ядра и панели этот пакет не добавляет. Если команда сообщает `lifeos-model is not installed`,
для её запуска нужен проверенный установочный файл пакета. Для обычных задач и чата он не требуется.

## Примеры и проверки

| команда | что делает |
|---|---|
| `lifeos brief` | сводка, разобранная моделью по ключу — пример, выключен без `brief_send: yes` |
| `lifeos check-ai` | проверка, что текст модели не попадает в указатель заметок — на выдуманном хранилище |
| `lifeos <своя>` | команда из `tools_dir` хранилища — [[svoya-komanda|Своя команда]] |
