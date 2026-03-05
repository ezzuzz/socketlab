import socket
import pickle

sock = socket.socket()
sock.bind(('', 9090))
sock.listen(1)
print("Pickle-сервер ждет объекты...")

conn, addr = sock.accept()
data = conn.recv(4096)
received_object = pickle.loads(data)
print(f"Получен объект от {addr}: {received_object}")

response_obj = {"status": "ok", "received": received_object}
conn.send(pickle.dumps(response_obj))

conn.close()
sock.close()
