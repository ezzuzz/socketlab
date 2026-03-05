import socket
import pickle

sock = socket.socket()
sock.connect(('127.0.0.1', 9090))

data_to_send = {'name': 'Alice', 'age': 30, 'grades': [5, 4, 5]}
print(f"Отправка объекта: {data_to_send}")

sock.send(pickle.dumps(data_to_send))
response_data = sock.recv(4096)
response_obj = pickle.loads(response_data)
print(f"Ответ от сервера: {response_obj}")

sock.close()
