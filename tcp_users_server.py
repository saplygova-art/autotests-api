import socket
import threading


HOST = "127.0.0.1"
PORT = 12345
MAX_CONNECTIONS = 10

# Список всех сообщений, полученных от клиентов
messages = []

# Блокировки для безопасной работы с общими данными из нескольких потоков
messages_lock = threading.Lock()
print_lock = threading.Lock()


def log(text):
    """Потокобезопасный вывод сообщений в консоль."""
    with print_lock:
        print(text)


def handle_client(client_socket, client_address):
    """Обрабатывает подключение одного клиента."""
    try:
        while True:
            data = client_socket.recv(1024)

            # Если клиент закрыл соединение, recv вернёт пустые данные
            if not data:
                break

            message = data.decode().strip()

            if not message:
                continue

            log(
                f"Пользователь с адресом: {client_address} "
                f"отправил сообщение: {message}"
            )

            # Добавляем сообщение в общую историю
            with messages_lock:
                messages.append(message)
                history = "\n".join(messages)

            # Отправляем клиенту всю историю сообщений
            client_socket.sendall(history.encode())

    except ConnectionResetError:
        # Клиент мог резко разорвать соединение
        pass

    finally:
        client_socket.close()


def main():
    # Создаём TCP-сокет
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Позволяет повторно использовать порт при перезапуске сервера
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # Привязываем сервер к адресу и порту
    server_socket.bind((HOST, PORT))

    # Сервер будет ожидать до 10 подключений в очереди
    server_socket.listen(MAX_CONNECTIONS)

    while True:
        # Принимаем новое подключение
        client_socket, client_address = server_socket.accept()

        log(
            f"Пользователь с адресом: {client_address} "
            f"подключился к серверу"
        )

        # Обрабатываем клиента в отдельном потоке,
        # чтобы сервер мог работать с несколькими клиентами одновременно
        client_thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address),
            daemon=True
        )
        client_thread.start()


if __name__ == "__main__":
    main()