import socket
import math
import random
import time

HOST = "127.0.0.1"
PORT = 8888

def f(x):
    return abs(math.sin(x)) * math.exp(-math.sin(x))

xs = [i * 0.1 for i in range(int((-math.pi) / 0.1), int((8 * math.pi) / 0.1))]

values = [f(x) for x in xs]

anomaly_positions = random.sample(range(len(values)), 3)

for p in anomaly_positions:
    values[p] = values[p] + random.uniform(5, 10)  # anomalie clară

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    print("Conectat la server.")

    for v in values:
        msg = f"{v}\n".encode()
        s.sendall(msg)
        time.sleep(0.1)

    print("Transmisie completă.")
