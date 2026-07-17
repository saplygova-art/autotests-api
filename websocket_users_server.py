import asyncio
import websockets


async def handle_client(websocket):

    message = await websocket.recv()

    print(f"Получено сообщение от пользователя: {message}")

    for i in range(1, 6):
        response = f"{i} Сообщение пользователя: {message}"
        await websocket.send(response)


async def main():
    # Запускаем сервер на localhost с портом 8765
    async with websockets.serve(handle_client, "localhost", 8765):
        print("Сервер запущен и ожидает подключения на ws://localhost:8765")
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())