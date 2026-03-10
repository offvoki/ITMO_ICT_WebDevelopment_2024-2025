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