# Лабораторна робота №3. Проектування REST API

## Завдання
Створити вебсервіс каталогу товарів з REST API (`/items` та `/items/<id>`), HTTP Basic аутентифікацією, обміном даними у форматі JSON та зберіганням користувачів і товарів у SQLite. Протестувати його у Postman та написати клієнт на requests.

## Запуск
```bash
pip install -r requirements.txt
python app.py
```
В окремому терміналі:
```bash
python client.py
```
Тестовий обліковий запис: `admin` / `admin123`.

## Реалізація
- [app.py](app.py): вебсервіс на Flask. Під час першого запуску створює базу `shop.db`, користувача та три товари. Пароль зберігається у вигляді хешу.
- [client.py](client.py): консольний клієнт на requests.

Товар має поля `id`, `name`, `price`, `color`, `quantity`.

| Метод | Endpoint | Дія |
|---|---|---|
| GET | `/items` | отримати каталог |
| POST | `/items` | додати товар |
| PUT | `/items` | замінити каталог |
| DELETE | `/items` | очистити каталог |
| GET | `/items/<id>` | отримати товар |
| PUT | `/items/<id>` | оновити товар |
| DELETE | `/items/<id>` | видалити товар |

## Результати
### Тестування у Postman

**1. Запит без аутентифікації.** `GET /items` без логіна та пароля повертає `401 Unauthorized`.

<img width="1096" height="401" alt="Снимок экрана 2027-01-01 123222" src="https://github.com/user-attachments/assets/fdb09e22-7e73-4589-8134-18bbb1c2f5d7" />

**2. Отримання каталогу.** `GET /items` з Basic Auth повертає список товарів, статус `200 OK`.

<img width="1089" height="468" alt="Снимок экрана 2027-01-01 123359" src="https://github.com/user-attachments/assets/d04f3fd1-acf0-4fc1-af24-893da70cbc2a" />

**3. Додавання товару.** `POST /items` створив товар `Marker` з id 5, статус `201 Created`.

<img width="1090" height="471" alt="Снимок экрана 2027-01-01 123500" src="https://github.com/user-attachments/assets/41e5dff4-c64a-497e-90ce-9d02b17f0983" />

**4. Оновлення товару.** `PUT /items/4` замінив дані товару з id 4 (раніше доданого через клієнт), статус `200 OK`.

<img width="1090" height="503" alt="Снимок экрана 2027-01-01 123633" src="https://github.com/user-attachments/assets/6d166cd2-c9a9-4aa9-8b94-809e7ec4bc08" />
**5. Видалення товару.** `DELETE /items/4` видалив товар з id 4, статус `200 OK`.

<img width="1087" height="419" alt="Снимок экрана 2027-01-01 123657" src="https://github.com/user-attachments/assets/ab7af949-6817-49de-8c8f-a3abc4ee0085" />




