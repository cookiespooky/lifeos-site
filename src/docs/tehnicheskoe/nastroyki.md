---
type: article
slug: nastroyki
title: Настройки lifeos.yaml
description: "Все ключи настроек хранилища по группам: папки, заметки, задачи, Telegram, почта, документы, источники. Секретов в файле нет."
section: "8 · Техническое"
order: 20
updated: 2026-12-15
---

`lifeos.yaml` лежит в корне хранилища. Формат плоский: `ключ: значение` или `ключ: [a, b]`, пути — от корня
хранилища. **Секретов здесь нет**: ключи, пароли и сессии — в `~/.config/lifeos/`. Значения, которые читает человек
(названия чатов, папок, разделов), — на языке хранилища. Образец со всеми ключами — `lifeos.example.yaml` в папке кода.

## Хранилище и заметки

| ключ | что задаёт |
|---|---|
| `owner` | ваше имя — для подсказок модели |
| `lang` | язык хранилища |
| `people`, `contacts` | папки заметок о людях и личных данных |
| `people_keys` | по каким свойствам узнавать собеседника: `[telegram = telegram, email = email]` |
| `tasks`, `inbox`, `templates` | папки задач, входящих, шаблонов |
| `skip_dirs` | папки, которые не читаются командами задач |
| `note_sections` | короткие имена разделов для `note append --section`: `[history = История]` |
| `daily_folder`, `daily_template`, `daily_section` | заметка дня без настроек Obsidian и раздел для ссылок |
| `task_sweep_from`, `task_sweep_to` | откуда и куда `task sweep` уносит закрытые задачи |
| `task_tag_file`, `task_tag_inbox_section` | файл и раздел для `task add --tag-section` |
| `digest_template`, `digest_title`, `digest_label` | заметка разбора входящих |
| `tools_dir`, `collectors` | свои команды хранилища и какие из них — сборщики сводки |
| `model_deny` | папки, которые не видит модель по ключу |
| `components`, `component_statuses` | каталог продукта: папка и статусы |

## Telegram

| ключ | что задаёт |
|---|---|
| `work_chats` | группы, которые сводка показывает целиком |
| `graph_chats` | группы для графа круга общения; по умолчанию — `work_chats` |
| `tg_source: bot` | Telegram только через бота: аккаунт не читается |
| `tg_channel` | ваш канал: его личные сообщения тоже читаются |
| `tg_auto_files`, `tg_files_skip`, `tg_files` | сохранять ли файлы сами, из каких чатов не сохранять, куда |
| `bot_host`, `bot_key`, `bot_dir`, `bot_name` | где работает бот, ключ SSH, папка бота, имя второго бота |
| `bot_send_chats` | группы, куда бот может писать с `--yes`; пусто — никуда |
| `bot_notes` | папка шаблонов: принятое ботом — сразу заметками |

## Почта и календари

| ключ | что задаёт |
|---|---|
| `mail_host`, `mail_account` | ящик IMAP; вместе включают почту в сводке |
| `mail_keychain` | пункт Связки ключей macOS с паролем |
| `mail_boxes` | ещё ящики: `[имя = сервер / адрес / пункт Связки]` |
| `mail_files` | куда класть вложения |
| `calendars` | имена календарей; адреса — в `~/.config/lifeos/calendar/<имя>` |

## Документы

| ключ | что задаёт |
|---|---|
| `document_type`, `document_templates`, `document_dictionary` | вид заметки-документа, папка шаблонов, словарь языка |
| `document_properties`, `document_links`, `document_inherit`, `document_keys` | какие свойства читаются, какие — ссылки, что наследуется, как названы |
| `document_numbering` | правило номеров: `[* = year \| {n}]` |
| `document_lines_folder`, `document_line_keys`, `document_line_filter` | строки сделки для таблиц |
| `currency`, `chrome` | валюта по умолчанию, путь к браузеру |

## Источники и продвижение

| ключ | что задаёт |
|---|---|
| `sber_client_id`, `sber_accounts`, `sber_label` | Сбербизнес |
| `vtb_endpoint`, `vtb_cert`, `vtb_accounts`, `vtb_label` | ВТБ Бизнес |
| `mp_low_stock` | порог «кончается» на маркетплейсах (по умолчанию 3) |
| `vk_groups`, `max_chats` | сообщества VK, чаты Max |
| `yougile_board` | доска YouGile |
| `regru_proxy` | выходить к REG.RU через постоянный адрес |
| `lava_host`, `lava_key`, `lava_dir`, `lava_notes`, `lava_notify` | приёмник lava.top |
| `yc_folder`, `wordstat_per_hour` | Вордстат: папка Yandex Cloud, квота в час |
| `yadirect_dir`, `yadirect_login`, `yadirect_counter`, `yadirect_regions`, `yadirect_schedule`, `yadirect_negative` | Директ |
| `brief_send`, `model_url`, `model_name`, `brief_context`, `brief_personal`, `brief_history`, `brief_backlog`, `brief_prompt` | разбор моделью по ключу |

## Переменные окружения

| переменная | что делает |
|---|---|
| `LIFEOS_VAULT` | путь к хранилищу; иначе ищется `lifeos.yaml` в текущей папке и выше |
| `LIFEOS_CONF` | папка ключей; по умолчанию `~/.config/lifeos` — для второго хранилища своя |
| `LIFEOS_BROWSER` | браузер для PDF |

## Копии, карта и дополнительные инструменты

| ключ | что задаёт |
|---|---|
| `backup_repo`, `backup_paths` | локальный Git-репозиторий зашифрованных копий и дополнительные источники |
| `hub_lock`, `workspace_dir` | файл владения и состояние пульта для передачи между машинами |
| `vault_map`, `vault_map_sources` | файл навигационной карты и её источники; приватные пути исключаются |
| `required_tools` | обязательные пакеты для проверки `lifeos update-plan --json` перед обновлением |

Пароль restic хранится в CONF/restic-password и не входит в снимок. Установка не назначает роль машины и не включает расписания.

Перед обновлением запустите `lifeos update-plan --json`. Если нужны панель, Articles или Model,
команда вызывает у каждого из этих пакетов `--help` и ждёт до 10 секунд. Остальные программы из
`required_tools` она проверяет без запуска. Код выхода 3 означает, что обновление нужно отложить.
В `missing` перечислены недоступные команды, в `failed` указаны ошибки запуска. После исправления
повторите проверку и убедитесь, что `ready` стало `true`.
