import os
import socket

HOST = "127.0.0.1"
PORT = 5000
BUFFER_SIZE = 4096

filename = input("Введіть назву текстового файлу: ").strip()

if not os.path.isfile(filename):
    print("Файл не знайдено")
else:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((HOST, PORT))
            with open(filename, "rb") as file:
                while data := file.read(BUFFER_SIZE):
                    client.sendall(data)
            client.shutdown(socket.SHUT_WR)
            print("Відповідь сервера:", client.recv(BUFFER_SIZE).decode("utf-8"))
    except ConnectionRefusedError:
        print("Не вдалося підключитися. Спочатку запустіть server.py")
