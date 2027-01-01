import requests

URL = "http://127.0.0.1:5000/items"


def input_item():
    return {
        "name": input("Назва: "),
        "price": float(input("Ціна: ")),
        "color": input("Колір: "),
        "quantity": int(input("Кількість: ")),
    }


def show(response):
    print("Статус:", response.status_code)
    print(response.json())


session = requests.Session()
session.auth = (input("Логін: "), input("Пароль: "))

while True:
    print("\n1 - каталог, 2 - товар за id, 3 - додати, 4 - оновити, 5 - видалити, 0 - вихід")
    choice = input("Вибір: ")
    try:
        if choice == "1":
            show(session.get(URL, timeout=5))
        elif choice == "2":
            show(session.get(f"{URL}/{int(input('ID: '))}", timeout=5))
        elif choice == "3":
            show(session.post(URL, json=input_item(), timeout=5))
        elif choice == "4":
            item_id = int(input("ID: "))
            show(session.put(f"{URL}/{item_id}", json=input_item(), timeout=5))
        elif choice == "5":
            show(session.delete(f"{URL}/{int(input('ID: '))}", timeout=5))
        elif choice == "0":
            break
    except ValueError:
        print("Неправильне значення")
    except requests.ConnectionError:
        print("Немає з'єднання. Спочатку запустіть app.py")
