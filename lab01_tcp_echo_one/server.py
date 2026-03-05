import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind(('', 9090))
sock.listen(1)

print("Сервер запущен, ожидает подключения...")
conn, addr = sock.accept()
print(f"Подключен клиент: {addr}")

data = conn.recv(1024)
print(f"Получено: {data.decode('utf-8')}")

conn.send(data)
conn.close()
sock.close()
print("Сервер завершил работу.")
