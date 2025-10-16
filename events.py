from config import sio
from mytypes import EnvironDict
from typing import Any
import time


@sio.event
def connect(sid: str, environ: EnvironDict) -> None:
    """
    Обрабатывает подключение клиента к серверу Socket.IO.

    :param sid: Идентификатор сессии клиента
    :param environ: Словарь с WSGI-окружением подключения
    """

    print(sid, "connected")
    sio.emit("message", data={"content": "Пользователь пришел"}, skip_sid=sid)
    sio.emit("message", data={"content": "Добро пожаловать на сервер!"}, to=sid)


@sio.event
def disconnect(sid: str) -> None:
    """
    Обрабатывает отключение клиента от сервера Socket.IO.

    :param sid: Идентификатор сессии клиента
    """

    print(f"Клиент {sid} отключен")



@sio.event
def message(sid, data: dict[str, Any]):
    print(f"Клиент проходит через message {sid}")
    sio.emit("message", data={"content": data}, to=sid)



@sio.on('*')
def any_event(event, sid, data, data_2, data_3):
    print("HERERERERE")
    print("event", event, type(event))
    print("sid", sid, type(sid))
    print("data", data, type(data))
    print("data_2", data_2, type(data_2))
    print("data_3", data_3, type(data_3))
    # Без to=sid, emit отсылается всем, если нет текущего контекста
    sio.emit("error", {"message": f"Нет такого ивента {event}"}, to=sid)


