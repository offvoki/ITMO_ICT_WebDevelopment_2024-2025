# Задание 1

## Описание
Реализована клиентская и серверная часть простого TCP‑эха. Клиент отправляет серверу сообщение `Hello, server`, сервер выводит его у себя и отвечает `Hello, client`, что отображается на стороне клиента.

## Стек
- Язык: Python
- Библиотека: `socket`
- Протокол: TCP

## Как запускать
1. Сервер: `python server.py`
2. Клиент: `python client.py`

## Код

### `client.py`
```python
import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("localhost", 8080))
client_socket.sendall(b"Hello, server!")

response = client_socket.recv(1024)
print(f"Ответ от сервера: {response.decode()}")
```

### `server.py`
```python
import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("localhost", 8080))
server_socket.listen(1)
print("Сервер запущен на 8080")

conn, addr = server_socket.accept()
print(f"Подключен: {addr}")

message = conn.recv(1024)
print(f"Получено: {message.decode()}")

conn.sendall(b"Hello, client!")
conn.close()
```

## Скриншоты

![Сервер](../assets/lr1/img.png)
![Клиент](../assets/lr1/img_1.png)

