# Лабораторна робота №2. Робота з HTTP протоколом, запитами та публічними API

## Завдання
5. [Medium-Hard] Написати обробку GET-запиту `http://127.0.0.1:8000/currency?<param>`, де `param`:
- `today`: курс USD на сьогодні;
- `yesterday`: курс USD на попередній день.

Курси запитуються динамічно з API НБУ.

## Запуск
```bash
pip install -r requirements.txt
python app.py
```

## Реалізація
Сервер написаний на Flask і працює на порту 8000. За параметром у URL програма визначає дату за допомогою `datetime`, надсилає запит до API НБУ бібліотекою requests та повертає курс текстом. Для запиту без потрібного параметра повертається код 400, а якщо курс отримати не вдалося, код 502.

## Результати
Запуск сервера:

<img width="966" height="125" alt="Снимок экрана 2027-01-01 125446" src="https://github.com/user-attachments/assets/fabe13cb-61ef-4179-ad1a-619b75cc3a83" />

Запит `/currency?today`:

<img width="399" height="120" alt="Снимок экрана 2027-01-01 125530" src="https://github.com/user-attachments/assets/48a5f58e-671f-4868-b199-8ea4991f3093" />

Запит `/currency?yesterday`:

<img width="424" height="139" alt="Снимок экрана 2027-01-01 125558" src="https://github.com/user-attachments/assets/7b940091-4d6e-4e9f-9223-c26fbffe86b8" />

