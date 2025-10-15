import eventlet
import events
from config import app

if __name__ == "__main__":
    # Запускаем WSGI-сервер через eventlet
    eventlet.wsgi.server(eventlet.listen(('', 8000)), app)
