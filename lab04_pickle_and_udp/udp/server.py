import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(('', 9091))
print("UDP-сервер слушает порт 9091... (Ctrl+C для выхода)")

while True:
    data, addr = sock.recvfrom(1024)
    print(f"Получено от {addr}: {data.decode()}")
    sock.sendto(data, addr)
