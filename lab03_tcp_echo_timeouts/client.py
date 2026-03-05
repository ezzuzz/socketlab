import socket
import time

sock = socket.socket()
sock.connect(('127.0.0.1', 9090))

messages = ["Hello", "Slow message", "Bye"]
for msg in messages:
    print(f"Отправка: {msg}")
    sock.send(msg.encode())
    if msg == "Slow message":
        time.sleep(4)
    data = sock.recv(1024)
    print(f"Ответ: {data.decode()}")

sock.close()
