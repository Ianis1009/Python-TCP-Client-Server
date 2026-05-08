import socket


HOST = "127.0.0.1"
PORT = 8080

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

while True:
    msg = input("Client: ")
    client.send(msg.encode())
    if msg.lower() == "exit":
        print("Inchidere client.")
        break

    response = client.recv(1024).decode()
    print("Server: ", response)

client.close()
