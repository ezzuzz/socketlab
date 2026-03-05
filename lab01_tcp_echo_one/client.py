import socket

sock = socket.socket()
sock.connect(('127.0.0.1', 9090))

message = "Hello, server!"
print(f"Отправка: {message}")
sock.send(message.encode('utf-8'))

data = sock.recv(1024)
print(f"Ответ сервера: {data.decode('utf-8')}")

sock.close()
