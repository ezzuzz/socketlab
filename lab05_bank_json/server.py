import socket
import json

sock = socket.socket()
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('', 9092))
sock.listen(5)
print("JSON Bank сервер запущен...")

accounts = {
    "12345": {"balance": 1000.0, "pin": "1111"},
    "67890": {"balance": 500.0, "pin": "2222"},
}

while True:
    conn, addr = sock.accept()
    print(f"Клиент {addr} подключился")
    data = conn.recv(4096)
    if not data:
        conn.close()
        continue

    try:
        request = json.loads(data.decode())
        print(f"Запрос: {request}")

        response = {"status": "error", "message": "Unknown operation"}
        if request.get("operation") == "balance":
            acc_num = request.get("account")
            pin = request.get("pin")
            if acc_num in accounts and accounts[acc_num]["pin"] == pin:
                response = {"status": "ok", "balance": accounts[acc_num]["balance"]}
            else:
                response = {"status": "error", "message": "Invalid account or PIN"}

    except json.JSONDecodeError:
        response = {"status": "error", "message": "Invalid JSON"}

    conn.send(json.dumps(response).encode())
    conn.close()
