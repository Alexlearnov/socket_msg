from typing import Callable, TypedDict, IO, BinaryIO


class EnvironDict(TypedDict, total=False):
    """
    WSGI-окружение клиента, передаваемое в socketio.Server.connect.

    Содержит стандартные WSGI-поля и дополнительные от eventlet.
    """

    # --- WSGI стандартные ключи ---

    wsgi_errors: IO[str]  # Поток для вывода ошибок (обычно <_io.TextIOWrapper>, stderr)
    wsgi_version: tuple[int, int]  # Версия WSGI-интерфейса, например (1, 0)
    wsgi_multithread: bool  # True, если приложение поддерживает многопоточность
    wsgi_multiprocess: bool  # True, если приложение может работать в нескольких процессах
    wsgi_run_once: bool  # True, если сервер запускает приложение один раз (например, CGI)
    wsgi_url_scheme: str  # Схема URL, обычно "http" или "https"
    wsgi_input: BinaryIO  # Поток ввода запроса (обычно тело запроса)

    # --- Eventlet специфичные ключи ---

    eventlet_input: BinaryIO  # Поток ввода от Eventlet (обычно эквивалентен wsgi_input)
    eventlet_posthooks: list  # Список хуков, вызываемых после обработки запроса
    eventlet_set_idle: Callable[..., None]  # Функция для перевода соединения в режим ожидания

    # --- HTTP-заголовки и служебные поля ---

    REQUEST_METHOD: str  # Метод запроса, например "GET", "POST"
    SCRIPT_NAME: str  # Имя скрипта (префикс URL, у WSGI-приложений часто пустое)
    RAW_PATH_INFO: str  # Путь запроса в сыром виде (необработанный)
    PATH_INFO: str  # Обработанный путь запроса (без SCRIPT_NAME)
    QUERY_STRING: str  # Строка запроса (после ?)
    CONTENT_TYPE: str  # Тип содержимого (например, "application/json")
    SERVER_PROTOCOL: str  # Версия протокола, например "HTTP/1.1"
    SERVER_NAME: str  # Имя хоста сервера
    SERVER_PORT: str  # Порт сервера (в виде строки)
    REMOTE_ADDR: str  # IP-адрес клиента
    REMOTE_PORT: str  # Порт клиента (в виде строки)
    GATEWAY_INTERFACE: str  # Строка "CGI/1.1" для совместимости с CGI-интерфейсом
    headers_raw: tuple[tuple[str, str], ...]  # HTTP-заголовки в виде списка пар (ключ, значение)
    HTTP_SEC_WEBSOCKET_VERSION: str  # Версия WebSocket-протокола от клиента
    HTTP_SEC_WEBSOCKET_KEY: str  # Уникальный ключ WebSocket-соединения от клиента
    HTTP_CONNECTION: str  # Значение заголовка Connection (обычно "Upgrade")
    HTTP_UPGRADE: str  # Значение заголовка Upgrade (обычно "websocket")
    HTTP_SEC_WEBSOCKET_EXTENSIONS: str  # Используемые расширения WebSocket (например, сжатие)
    HTTP_HOST: str  # Значение заголовка Host (адрес и порт сервера)
