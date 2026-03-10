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