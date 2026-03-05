import socket

sock = socket.socket()
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('', 9090))
sock.listen(5)
sock.settimeout(5.0)
print("Сервер запущен. Таймаут accept() - 5 сек. (Ctrl+C для выхода)")

while True:
    try:
        conn, addr = sock.accept()
        conn.settimeout(3.0)
        print(f"Клиент {addr} подключился")
        while True:
            try:
                data = conn.recv(1024)
                if not data:
                    break
                print(f"Получено: {data.decode()}")
                conn.send(data)
            except socket.timeout:
                print(f"Таймаут recv() от {addr}, но соединение живет")
        conn.close()
    except socket.timeout:
        print("Новых клиентов нет, продолжаю слушать...")
