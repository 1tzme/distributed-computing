import socket
import json
import uuid
import time

SERVER_IP = "98.93.9.175"
PORT = 5000
TIMEOUT = 2
RETRIES = 3

request = {
    "request_id": str(uuid.uuid4()),
    "method": "add",
    "params": {
        "a": 10,
        "b": 20
    }
}

for attempt in range(1, RETRIES + 1):
    try:
        print(f"Attempt {attempt}...")

        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.settimeout(TIMEOUT)
        client_socket.connect((SERVER_IP, PORT))

        client_socket.sendall(json.dumps(request).encode())

        response = client_socket.recv(1024)
        response = json.loads(response.decode())

        print("RPC Result:", response)
        client_socket.close()
        break

    except socket.timeout:
        print("Timeout occurred. Retrying...")
        time.sleep(1)

    except Exception as e:
        print("Error:", e)

else:
    print("RPC failed after retries")