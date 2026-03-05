import socket
import json

sock = socket.socket()
sock.connect(('127.0.0.1', 9092))

request = {
    "operation": "balance",
    "account": "12345",
    "pin": "1111"
}
print(f"Запрос: {request}")
sock.send(json.dumps(request).encode())

response_data = sock.recv(4096)
response = json.loads(response_data.decode())
print(f"Ответ сервера: {response}")

sock.close()
