
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = '127.0.0.1'
port = 5307

client.connect((host, port))

print("Connected to Echo Server")

roll = input("Enter Roll Number: ")
name = input("Enter Name: ")

message = roll + " " + name

client.sendall(message.encode())

data = client.recv(1024)

print("Server Response:", data.decode())

client.close()
