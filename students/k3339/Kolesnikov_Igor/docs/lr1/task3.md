# Задание 3

## Описание
Реализовать серверную часть приложения. Клиент подключается к серверу, и в ответ получает HTTP-сообщение, содержащее HTML-страницу, которая сервер подгружает из файла index.html.


## Стек
- Язык: Python
- Библиотека: socket
- Протокол: TCP

## Как запускать
Сервер: `python server.py`


## Код


### `server.py`
```python
import socket

HOST = '127.0.0.1'
PORT = 8080


def main():
    # Создаём TCP сокет
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Привязываем сокет к адресу и порту
    server_socket.bind((HOST, PORT))

    # Начинаем прослушивание подключений
    server_socket.listen(5)

    print(f"HTTP сервер запущен на http://{HOST}:{PORT}")

    while True:
        # Принимаем подключение клиента
        client_socket, client_address = server_socket.accept()

        # Получаем HTTP запрос
        request = client_socket.recv(1024).decode('utf-8')
        print("Получен запрос:")
        print(request)

        # Открываем HTML файл
        with open("index.html", "r", encoding="utf-8") as file:
            html = file.read()

        # Формируем HTTP ответ
        response = "HTTP/1.1 200 OK\n"
        response += "Content-Type: text/html; charset=utf-8\n\n"
        response += html

        # Отправляем ответ клиенту
        client_socket.send(response.encode('utf-8'))

        # Закрываем соединение
        client_socket.close()


if __name__ == "__main__":
    main()
```
### `index.html`
```html
<!DOCTYPE html>
<html>
<head>
    <title>Socket Web Server</title>
</head>
<body>
    <h1>Веб-сервер на Python</h1>
    <p>Успех</p>
</body>
</html>
```

## Скриншоты
![Сервер](../assets/lr1/img_3_1.png)
