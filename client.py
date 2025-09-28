import socket

# Criar socket TCP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Conectar ao servidor
server_ip = '127.0.0.1'
port = 12345
client_socket.connect((server_ip, port))
print("Conectado ao servidor!")

# Enviar Mensagem
try:
    while True:
        msg = input("Cliente: ")
        client_socket.send(msg.encode())
        resp = client_socket.recv(1024).decode()
        print(f"Servidor: {resp}")
except ConnectionAbortedError:
    print("Conexão abortada pelo servidor")
client_socket.close()

