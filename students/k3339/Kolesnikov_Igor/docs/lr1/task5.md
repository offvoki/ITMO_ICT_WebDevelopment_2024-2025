# Задание 5

## Описание
Написать простой веб-сервер для обработки GET и POST HTTP-запросов с помощью библиотеки socket в Python.

## Стек
- Язык: Python
- Библиотека: socket
- Протокол: HTTP

## Как запускать
1. Сервер: `python server.py`
2. Добавление данных через curl


```bash
curl -X POST -d "subject=Web&grade=5" http://localhost:8081/
curl --data "subject=Python&grade=4" http://localhost:8081/
```

## Код
`server.py`
```python
import socket
import threading

HOST = '127.0.0.1'
PORT = 9090

# Список подключенных клиентов
clients = []

# Список имен пользователей
names = []


def broadcast(message):
    # Отправляем сообщение всем клиентам
    for client in clients:
        client.send(message)


def handle_client(client):
    # Обрабатываем сообщения клиента
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)

            # Удаляем клиента из списка
            clients.remove(client)
            client.close()

            name = names[index]
            names.remove(name)

            broadcast(f"{name} вышел из чата".encode('utf-8'))
            break


def main():
    # Создаем TCP сокет
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Привязываем сервер к адресу и порту
    server.bind((HOST, PORT))

    # Начинаем прослушивание подключений
    server.listen()

    print(f"Сервер чата запущен {HOST}:{PORT}")

    while True:
        # Принимаем подключение клиента
        client, address = server.accept()

        print(f"Подключился {address}")

        # Запрашиваем имя пользователя
        client.send("NAME".encode('utf-8'))

        name = client.recv(1024).decode('utf-8')

        names.append(name)
        clients.append(client)

        print(f"Имя пользователя: {name}")

        # Сообщаем всем о новом пользователе
        broadcast(f"{name} присоединился к чату".encode('utf-8'))

        # Запускаем поток для клиента
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()


if __name__ == "__main__":
    main()
```

## Скриншоты
![Сайт](../assets/lr1/img_5.png)
