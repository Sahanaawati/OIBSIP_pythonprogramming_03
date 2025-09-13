import socket
import threading

def receive_messages(client):
    while True:
        try:
            msg = client.recv(1024).decode("utf-8")
            if msg:
                print(f"\n{msg}")
        except:
            print("Connection closed by server.")
            break

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("127.0.0.1", 5555))  # connect to server
    print("[CONNECTED] Type messages below...\n")

    # Start thread for receiving messages
    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.start()

    while True:
        msg = input("")
        if msg.lower() == "exit":
            break
        client.send(msg.encode("utf-8"))

    client.close()

if __name__ == "__main__":
    start_client()