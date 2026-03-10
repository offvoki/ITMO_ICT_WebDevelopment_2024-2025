import socket

HOST = '127.0.0.1'
PORT = 8081

# Список для хранения оценок
grades = []


def generate_page():
    # Формируем HTML страницу
    html = """
    <html>
    <head>
        <title>Оценки по дисциплинам</title>
    </head>
    <body>
        <h2>Добавить оценку</h2>

        <form method="POST">
            Дисциплина: <input name="subject"><br><br>
            Оценка: <input name="grade"><br><br>
            <button type="submit">Добавить</button>
        </form>

        <h2>Список оценок</h2>
        <ul>
    """

    # Добавляем оценки в HTML
    for subject, grade in grades:
        html += f"<li>{subject}: {grade}</li>"

    html += """
        </ul>
    </body>
    </html>
    """

    return html


def main():
    # Создаем TCP сокет
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Привязываем сокет к адресу и порту
    server_socket.bind((HOST, PORT))

    # Начинаем прослушивание
    server_socket.listen(5)

    print(f"Сервер запущен http://{HOST}:{PORT}")

    while True:
        # Принимаем подключение клиента
        client_socket, address = server_socket.accept()

        # Получаем HTTP запрос
        request = client_socket.recv(1024).decode('utf-8')

        # Проверяем POST запрос
        if "POST" in request:

            # Получаем тело запроса
            body = request.split("\r\n\r\n")[1]

            # Разбираем параметры
            params = body.split("&")

            subject = params[0].split("=")[1]
            grade = params[1].split("=")[1]

            # Сохраняем данные
            grades.append((subject, grade))

        # Генерируем HTML страницу
        html = generate_page()

        # Формируем HTTP ответ
        response = "HTTP/1.1 200 OK\r\n"
        response += "Content-Type: text/html; charset=utf-8\r\n\r\n"
        response += html

        # Отправляем ответ клиенту
        client_socket.send(response.encode('utf-8'))

        # Закрываем соединение
        client_socket.close()


if __name__ == "__main__":
    main()