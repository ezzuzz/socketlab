import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ('127.0.0.1', 9091)

message = "UDP message!"
print(f"Отправка: {message}")
sock.sendto(message.encode(), server_address)

data, _ = sock.recvfrom(1024)
print(f"Ответ: {data.decode()}")

sock.close()
