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

Для работы в браузере скачайте [панель 0.3.12](https://github.com/cookiespooky/lifeos-panel/releases/tag/v0.3.12). Понадобится Node.js.
Запустите команды из папки установленного ядра. На Windows используйте Git Bash и команду `python`, если `python3` недоступна.
Сверьте SHA-256 с `panel-release.json`. Установщик проверит файл перед запуском pip.

```bash
curl --fail --location --proto '=https' -o lifeos_panel-0.3.12-py3-none-any.whl https://github.com/cookiespooky/lifeos-panel/releases/download/v0.3.12/lifeos_panel-0.3.12-py3-none-any.whl
python3 bin/install-panel --venv .venv --wheel lifeos_panel-0.3.12-py3-none-any.whl --sha256 a5db0be7f7213ce1d9277c0ebcbbe94e53b22b174974315b2b7ffdc1f3b8b3ab
lifeos workspace --help
```

В папке хранилища выполните `lifeos workspace run` и откройте в браузере адрес из терминала.
Оставьте терминал открытым. Чтобы остановить панель, нажмите Ctrl+C.
Для установки из полного локального комплекта сохраните папки `core/` и `packages/` рядом.
В этом случае из `core/` выполните `python3 bin/install-panel --venv .venv --dry-run`, затем повторите без `--dry-run`.

```bash
lifeos tools add tg-tool docgen autoposter notepub
lifeos tools installed
```

Скрипт сборки сайта сначала смотрит `LIFEOS_PYTHON`, затем проверяет Python с PyYAML в `.venv` ядра. Если такого окружения нет, он ищет Python 3.10+ по командам `python3`, `python` и `py -3`.

## Системы

| система | что работает |
|---|---|
| macOS | CLI проверен в отдельных HOME/CONF на Intel Mac; чистый системный профиль ещё не проверен |
| Linux | Для PDF нужен браузер на базе Chromium. Для распознавания сканов нужна macOS |
| Windows | Нужны Git Bash и Python 3.10+. После установки откройте Git Bash заново, чтобы увидеть обновлённый PATH |

Для передачи хранилища между машинами используйте restic 0.20.0 или совместимую версию. В Ubuntu 24.04
restic 0.16.4 умеет создавать снимки, но не поддерживает параметры восстановления, нужные для передачи.
Команда `lifeos hub take` проверяет их до обращения к удалённому репозиторию.

Для сборки сайта обновите Notepub командой `lifeos tools add notepub`. В этом комплекте закреплена версия
v0.1.11 с исправлением записи индекса на Windows.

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
