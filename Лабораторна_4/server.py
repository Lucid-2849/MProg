import socket

HOST = "127.0.0.1"
PORT = 5000
BUFFER_SIZE = 4096

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.bind((HOST, PORT))
    server.listen()
    print(f"Сервер очікує підключення на {HOST}:{PORT}")

    connection, address = server.accept()
    with connection:
        print(f"Підключився клієнт: {address}")
        size = 0
        with open("received.txt", "wb") as file:
            while data := connection.recv(BUFFER_SIZE):
                file.write(data)
                size += len(data)
        print(f"Отримано {size} байт, файл збережено як received.txt")
        connection.sendall("Файл отримано".encode("utf-8"))
