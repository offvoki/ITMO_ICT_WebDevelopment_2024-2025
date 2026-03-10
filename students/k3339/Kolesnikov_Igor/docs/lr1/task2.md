# Задание 2

## Описание
Вариант по журналу: 17 Вариант задания: 2

Реализовать клиентскую и серверную часть приложения. Клиент запрашивает выполнение расчёта квадратного уравнения, параметры которого вводятся с клавиатуры. Сервер обрабатывает данные и возвращает результат клиенту.

## Стек
- Язык: Python
- Библиотека: socket
- Протокол: TCP

## Как запускать
1. Сервер: `python server.py`
2. Клиент: `python client.py`

## Код
### `server.py`
```python
import socket
import math

HOST = '127.0.0.1'
PORT = 9090


def main():
    # Создаём TCP сокет
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Привязываем сокет к адресу и порту
    server_socket.bind((HOST, PORT))

    # Ожидаем подключения клиентов
    server_socket.listen(5)

    print(f"Сервер запущен на {HOST}:{PORT}")

    while True:
        # Принимаем подключение клиента
        client_socket, client_address = server_socket.accept()

        print(f"Подключен клиент: {client_address}")

        # Получаем данные от клиента
        data = client_socket.recv(1024).decode('utf-8')

        # Разбиваем строку на коэффициенты
        a, b, c = map(float, data.split())

        # Вычисляем дискриминант
        d = b**2 - 4*a*c

        # Определяем корни уравнения
        if d > 0:
            x1 = (-b + math.sqrt(d)) / (2*a)
            x2 = (-b - math.sqrt(d)) / (2*a)
            result = f"Два корня: x1 = {x1}, x2 = {x2}"
        elif d == 0:
            x = -b / (2*a)
            result = f"Один корень: x = {x}"
        else:
            result = "Корней нет"

        # Отправляем результат клиенту
        client_socket.send(result.encode('utf-8'))

        # Закрываем соединение
        client_socket.close()


if __name__ == "__main__":
    main()
```
### `client.py`
```python
import socket

HOST = '127.0.0.1'
PORT = 9090


def main():
    # Создаём TCP сокет
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Подключаемся к серверу
    client_socket.connect((HOST, PORT))

    # Вводим коэффициенты квадратного уравнения
    a = input("Введите a: ")
    b = input("Введите b: ")
    c = input("Введите c: ")

    # Формируем строку с данными
    data = f"{a} {b} {c}"

    # Отправляем данные серверу
    client_socket.send(data.encode('utf-8'))

    # Получаем результат от сервера
    result = client_socket.recv(1024)

    # Выводим результат
    print("Результат:", result.decode('utf-8'))

    # Закрываем сокет
    client_socket.close()


if __name__ == "__main__":
    main()
```

## Скриншоты
![Сервер](../assets/lr1/img_2_1.png)
![Клиент](../assets/lr1/img_2_2.png)
