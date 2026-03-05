import socket

sock = socket.socket()
sock.connect(('127.0.0.1', 9090))

for i in range(3):
    message = f"Message {i+1}"
    print(f"Отправка: {message}")
    sock.send(message.encode())
    data = sock.recv(1024)
    print(f"Ответ: {data.decode()}")

sock.close()
