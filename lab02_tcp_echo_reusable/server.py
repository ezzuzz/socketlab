import socket

sock = socket.socket()
sock.bind(('', 9090))
sock.listen(5)
print("Сервер запущен, ожидание клиентов... (Ctrl+C для выхода)")

while True:
    conn, addr = sock.accept()
    print(f"Новый клиент: {addr}")
    while True:
        data = conn.recv(1024)
        if not data:
            print(f"Клиент {addr} отключился")
            break
        print(f"Получено от {addr}: {data.decode()}")
        conn.send(data)
    conn.close()
