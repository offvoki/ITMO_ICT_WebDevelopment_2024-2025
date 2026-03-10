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