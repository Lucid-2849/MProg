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

![401](images/postman_401.png)

**2. Отримання каталогу.** `GET /items` з Basic Auth повертає список товарів, статус `200 OK`.

![GET](images/postman_get.png)

**3. Додавання товару.** `POST /items` створив товар `Marker` з id 5, статус `201 Created`.

![POST](images/postman_post.png)

**4. Оновлення товару.** `PUT /items/4` замінив дані товару з id 4 (раніше доданого через клієнт), статус `200 OK`.

![PUT](images/postman_put.png)

**5. Видалення товару.** `DELETE /items/4` видалив товар з id 4, статус `200 OK`.

![DELETE](images/postman_delete.png)

### REST-клієнт

**1. Отримання каталогу.** Після введення логіна та пароля клієнт отримав список із трьох товарів, статус `200`.

![client GET](images/client_get.png)

**2. Додавання товару.** Клієнт створив новий товар з id 4, статус `201`.

![client POST](images/client_post.png)
