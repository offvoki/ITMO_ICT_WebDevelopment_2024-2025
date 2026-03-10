import socket

HOST = '127.0.0.1'
PORT = 9090


def main():
    # Создаём UDP сокет
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Привязываем сокет к адресу и порту
    server_socket.bind((HOST, PORT))

    print(f"Сервер запущен на {HOST}:{PORT}")

    while True:
        # Получаем сообщение от клиента
        client_data, client_address = server_socket.recvfrom(1024)

        # Выводим сообщение клиента
        print("Сообщение от клиента:", client_data.decode('utf-8'))

        # Формируем ответ клиенту
        message = "Hello, client"

        # Отправляем ответ клиенту
        server_socket.sendto(message.encode('utf-8'), client_address)


if __name__ == "__main__":
    main()