from config import sio
from mytypes import EnvironDict
from typing import Any

@sio.event
def connect(sid: str, environ: EnvironDict) -> None:
    """
    Обрабатывает подключение клиента к серверу Socket.IO.

    :param sid: Идентификатор сессии клиента
    :param environ: Словарь с WSGI-окружением подключения
    """

    print(f"Клиент {sid} подключен")

@sio.event
def disconnect(sid: str) -> None:
    """
    Обрабатывает отключение клиента от сервера Socket.IO.

    :param sid: Идентификатор сессии клиента
    """

    print(f"Клиент {sid} отключен")


@sio.on('*')
def catch_all(event, sid, data):
    print("HEEREREER")
    sio.emit("error", {"message": f"No handler for event {event}"})

@sio.event
def message(sid, data: dict[str, Any]):
    print(f"Клиент проходит через message ")



