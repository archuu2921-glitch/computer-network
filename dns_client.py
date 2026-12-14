
import socket

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "127.0.0.1"
port = 5307

# Connect to server
client_socket.connect((host, port))

# Enter domain name
domain = input("Enter domain name: ")

# Send domain to server
client_socket.send(domain.encode())

# Receive IP address
response = client_socket.recv(1024).decode()

print(response)

client_socket.close()
