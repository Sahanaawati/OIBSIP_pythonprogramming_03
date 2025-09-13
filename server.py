import socket
import threading

# Function to handle client messages
def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    while True:
        try:
            msg = conn.recv(1024).decode("utf-8")
            if not msg:
                break
            print(f"{addr}: {msg}")
            conn.send(f"Server received: {msg}".encode("utf-8"))
        except:
            break
    conn.close()
    print(f"[DISCONNECTED] {addr} disconnected.")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("127.0.0.1", 5555))  # localhost and port
    server.listen()
    print("[SERVER STARTED] Listening on 127.0.0.1:5555...")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    start_server()