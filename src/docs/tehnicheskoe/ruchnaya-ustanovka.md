---
type: article
slug: ruchnaya-ustanovka
title: Установка и обновление руками
description: "Что делает install.sh по шагам, как обновить код и дополнительные инструменты, Windows и Linux, второе хранилище, навыки без кода."
section: "8 · Техническое"
order: 40
updated: 2026-12-15
---

## Что делает `install.sh`

```bash
git clone https://github.com/cookiespooky/lifeos.git && cd lifeos
./install.sh ~/Documents/work
```

1. Находит Python 3.10+ (`python3`, `python`, `py -3`) и ставит зависимости в `.venv` папки кода.
2. Кладёт команду `lifeos` в `~/.local/bin`. На Windows дописывает эту папку в `PATH` пользователя Windows — агент
   берёт `PATH` оттуда, а не из `~/.bashrc`.
3. Создаёт `~/.config/lifeos/`.
4. В хранилище: `lifeos.yaml` из образца, папки `personalities/`, `contacts/`, `tasks/`, `inbox/`, `documents/`,
   `templates/documents/`, `locales/`, образцы шаблонов — только то, чего ещё нет.
5. Начинает `AGENTS.md` указанием применить метод (если карты нет) и дописывает раздел «Life OS: tools».
6. Подключает навыки ссылками в `.claude/skills/` хранилища — не в общую папку пользователя. Навык хранилища с тем же
   именем оставляет.
7. Добавляет `.lifeos/state/` в `.gitignore`.

Повторный запуск ничего не перезаписывает: «exists, left alone».

## Обновить

```bash
git -C <папка кода> pull
<папка кода>/install.sh <хранилище>   # дозаведёт новое и подтянет зависимости; ваше не тронет
lifeos tools update                   # дополнительные инструменты — до закреплённых версий
```

Что изменилось — в `CHANGELOG.md` папки кода.

## Дополнительные инструменты

`tg-tool`, `docgen`, `autoposter` и `notepub` — отдельные открытые проекты. Life OS закрепляет их версии в
`tools.lock` и ставит внутрь своей папки: пакеты Python — в `.venv`, программы — в `tools/bin`.

Для локальной разработки в `tools.lock` можно указать папку в `source` вместо Git-адреса. Относительный путь
считается от папки кода Life OS. Записи с `"development": true` не попадают в публичный экспорт.

Панель ставится отдельно из предоставленного пакета в окружение ядра:

```bash
.venv/bin/python -m pip install /path/to/lifeos_panel-0.3.1-py3-none-any.whl
.venv/bin/lifeos-panel paths --json
```

На Windows используется `.venv/Scripts/python`. В публичном `tools.lock` пока нет панели; `tools add lifeos-panel`
относится к разработческой копии. Команды `workspace`, `server`, `service` и `drop` передают выбранное хранилище
отдельной панели. До открытия нужен отдельно предоставленный исходник или wheel. Сам пакет не запускает службы.

```bash
lifeos tools add tg-tool docgen autoposter notepub
lifeos tools installed
```

Сборка образца сайта использует `LIFEOS_PYTHON`, а без него ищет Python 3.10+ как `python3`, `python` или `py -3`; отдельный `python3.exe` на Windows не требуется.

## Системы

| система | что работает |
|---|---|
| macOS | CLI проверен в отдельных HOME/CONF на Intel Mac; чистый системный профиль ещё не проверен |
| Linux | предусмотрен Ubuntu workflow; подтверждение точного кандидата и чистой установки учитывается отдельно; OCR сканов требует macOS |
| Windows | CLI из Git Bash с Python 3.10+; проверка установщика в отдельном профиле и служб требуется отдельно |

**Известное ограничение Windows:** сборка образца сайта с закреплённым Notepub v0.1.10 падает на синхронизации каталога артефактов (`Access is denied`). Нужна исправленная доступная версия движка и повторная проверка закреплённого пакета. Работа CLI и этот дополнительный маршрут проверяются отдельно.

## Второе хранилище

Одна папка кода обслуживает несколько хранилищ. Ключи у каждого свои:

```bash
mkdir -p ~/.config/lifeos-work
./install.sh ~/Documents/work-vault
cd ~/Documents/work-vault && LIFEOS_CONF=~/.config/lifeos-work lifeos path
```

Каждую команду во втором хранилище начинайте с `LIFEOS_CONF=…` — иначе она возьмёт ключи первого.

## Без кода

Метод и навыки работают без установки. Навык подключается папкой: скопируйте `skills/<имя>/` в `.claude/skills/`
хранилища (Claude Code) или назовите агенту файл `skills/<имя>/SKILL.md` (Codex и другие).

| навык | что делает | нужен ли код |
|---|---|---|
| `vault-init` | применить метод к папке | нет |
| `start` | начало сессии | нет; быстрее с `lifeos task` |
| `idea`, `decision`, `day-plan`, `language`, `navigation` | идеи, решения, план дня, язык, порядок | нет |
| `integration` | подключить источник | нет; источнику может понадобиться код |
| `site` | сайт на Notepub | только движок Notepub |
| `digest` | разбор входящих | да |
| `document`, `doc-template` | документ, шаблон | да, для PDF |
| `yadirect` | Яндекс Директ | да |
| `setup` | установка и подключение | да |
