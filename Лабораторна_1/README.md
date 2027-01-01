# Лабораторна робота №1. Робота з HTTP протоколом, запитами та публічними API

## Завдання
5. [Hard] На основі Telegram Bot API та [прикладу](https://gitlab.com/Athamaxy/telegram-bot-tutorial/-/blob/main/TutorialBot.py) створити бота, що підтримує команди menu, whisper, scream.

## Запуск
1. Встановити бібліотеки: `pip install -r requirements.txt`
2. Отримати токен у @BotFather та вставити його в `TutorialBot.py` замість `<YOUR_BOT_TOKEN_HERE>`
3. Запустити бота: `python TutorialBot.py`

## Реалізація
Бот написаний на Python з бібліотекою python-telegram-bot. Крім команд із завдання, він показує курси валют НБУ. Дані бот отримує GET-запитом через бібліотеку requests у форматі JSON, а графік за тиждень будує за допомогою matplotlib і надсилає в чат як зображення.

## Можливості бота
- `/menu` відкриває кнопки вибору валюти: USD, EUR, PLN
- `/rate USD` показує курс валюти
- `/chart USD` надсилає графік курсу за тиждень
- `/scream` вмикає відповіді великими літерами
- `/whisper` повертає звичайний режим
- на звичайні повідомлення бот відповідає їх копією
- якщо сайт НБУ недоступний, бот повідомляє про помилку

## Результати
<img width="481" height="839" alt="Снимок экрана 2027-01-01 113456" src="https://github.com/user-attachments/assets/7b68c06b-16d1-4364-ac1a-76eaa55b8385" />

