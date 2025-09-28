import socket

# Criar socket TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Definir IP e porta
host = '0.0.0.0'
port = 12345
server_socket.bind((host, port))
print(f"Servidor a correr em {host}: {port}")

# Colocar o servidor à escuta
server_socket.listen(5)
client_socket, client_adress = server_socket.accept()
print(f"Cliente conectado: {client_adress}")

while  True:
    data = client_socket.recv(1024).decode()
    print(f"Cliente: {data}")
    client_socket.send("Mensagem recebida!".encode())

client_socket.close()

