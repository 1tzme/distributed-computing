import socket
import json
import time

HOST = '0.0.0.0'
PORT = 5000

def add(a, b):
    return a + b

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"RPC Server listening on port {PORT}")

while True:
    conn, addr = server_socket.accept()
    print(f"Connection from {addr}")

    data = conn.recv(1024)
    if not data:
        conn.close()
        continue

    request = json.loads(data.decode())
    print("Received request:", request)

    # time sleep for artificial error
    # time.sleep(5)

    request_id = request["request_id"]
    method = request["method"]
    params = request["params"]

    if method == "add":
        result = add(params["a"], params["b"])
        response = {
            "request_id": request_id,
            "result": result,
            "status": "OK"
        }
    else:
        response = {
            "request_id": request_id,
            "status": "ERROR",
            "message": "Unknown method"
        }

    conn.sendall(json.dumps(response).encode())
    conn.close()