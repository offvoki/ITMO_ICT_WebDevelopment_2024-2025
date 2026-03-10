# Задание 4

## Описание
Реализовать многопользовательский чат.


## Стек
- Язык: Python
- Библиотека: socket
- Протокол: TCP

## Как запускать
1. Сервер: `python server.py`
2. Клиент: `python client.py`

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
`client.py`
```python
import socket
import threading

HOST = '127.0.0.1'
PORT = 9090

# Создаем TCP сокет
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Подключаемся к серверу
client.connect((HOST, PORT))

# Вводим имя пользователя
nickname = input("Введите имя: ")


def receive_messages():
    # Получаем сообщения от сервера
    while True:
        try:
            message = client.recv(1024).decode('utf-8')

            # Если сервер запрашивает имя
            if message == "NAME":
                client.send(nickname.encode('utf-8'))
            else:
                print(message)

        except:
            print("Ошибка соединения.")
            client.close()
            break


def send_messages():
    # Отправляем сообщения серверу
    while True:
        text = input()
        message = f"{nickname}: {text}"
        client.send(message.encode('utf-8'))


# Создаем поток для получения сообщений
receive_thread = threading.Thread(target=receive_messages)
receive_thread.start()

# Создаем поток для отправки сообщений
send_thread = threading.Thread(target=send_messages)
send_thread.start()
```

## Скриншоты
![Сервер](../assets/lr1/img_4_1.png)
![Клиент](../assets/lr1/img_4_2.png)
![Клиент](../assets/lr1/img_4_3.png)
