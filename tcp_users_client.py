import socket


HOST = "127.0.0.1"
PORT = 12345


def main():
    # Создаём клиентский TCP-сокет
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Подключаемся к серверу
    client_socket.connect((HOST, PORT))

    # Отправляем сообщение серверу
    client_socket.send("Привет, сервер!".encode())

    # Получаем ответ от сервера
    response = client_socket.recv(1024).decode()

    # Выводим ответ в консоль
    print(response)

    # Закрываем соединение
    client_socket.close()


if __name__ == "__main__":
    main()