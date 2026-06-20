import socket
import threading
import queue
import time

HOST = "127.0.0.1"
PORT = 5000

cola_tareas = queue.Queue()


def procesar_tarea(tarea):
    time.sleep(2)
    return f"Tarea procesada: {tarea.upper()}"


def worker():
    while True:
        tarea, conexion = cola_tareas.get()

        resultado = procesar_tarea(tarea)
        conexion.sendall(resultado.encode("utf-8"))
        conexion.close()

        cola_tareas.task_done()


def atender_cliente(conexion, direccion):
    print(f"Cliente conectado: {direccion}")

    tarea = conexion.recv(1024).decode("utf-8")
    print(f"Tarea recibida: {tarea}")

    cola_tareas.put((tarea, conexion))


def iniciar_servidor():
    for i in range(3):
        hilo = threading.Thread(target=worker, daemon=True)
        hilo.start()

    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((HOST, PORT))
    servidor.listen()

    print(f"Servidor escuchando en {HOST}:{PORT}")

    while True:
        conexion, direccion = servidor.accept()
        hilo_cliente = threading.Thread(
            target=atender_cliente,
            args=(conexion, direccion)
        )
        hilo_cliente.start()


if __name__ == "__main__":
    iniciar_servidor()