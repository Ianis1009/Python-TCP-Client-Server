import socket

HOST = "127.0.0.1"
PORT = 8080

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"Server pornit pe {HOST} : {PORT}")

conn, addr = server.accept()

while True:
    data = conn.recv(1024).decode()

    if not data:
        break
    print("Cliet:", data)
    if data.lower() == "exit":
        print("Client a inchis conexiunea.")
        break

    msg = input("Server: ")
    conn.send(msg.encode())

conn.close()
server.close()