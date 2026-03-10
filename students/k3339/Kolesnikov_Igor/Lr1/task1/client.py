import socket

HOST = '127.0.0.1'
PORT = 9090


def main():
    # Создаём UDP сокет
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Формируем сообщение для сервера
    message = "Hello, server"

    # Отправляем сообщение серверу
    client_socket.sendto(message.encode('utf-8'), (HOST, PORT))

    # Получаем ответ от сервера
    server_data, server_address = client_socket.recvfrom(1024)

    # Выводим ответ сервера
    print("Ответ от сервера:", server_data.decode('utf-8'))

    # Закрываем сокет
    client_socket.close()


if __name__ == "__main__":
    main()