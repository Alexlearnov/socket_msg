import socketio

# Создаем экземпляр синхронного сервера Socket.IO
sio: socketio.Server = socketio.Server()

# Создаем WSGI-приложение и связываем его с Socket.IO
app: socketio.WSGIApp = socketio.WSGIApp(sio)

