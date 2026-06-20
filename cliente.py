import socket

HOST = "127.0.0.1"
PORT = 5000

tarea = input("Ingrese una tarea para enviar al servidor: ")

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))

cliente.sendall(tarea.encode("utf-8"))

resultado = cliente.recv(1024).decode("utf-8")
print("Resultado recibido:", resultado)

cliente.close()