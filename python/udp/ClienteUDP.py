import socket

HOST = "localhost"
PORTA = 5011

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as cliente:

    print("[UDP] Conectado ao servidor. Digite 'sair' para encerrar.")

    while True:

        mensagem = input("> ")

        cliente.sendto(
            mensagem.encode("utf-8"),
            (HOST, PORTA)
        )

        resposta, _ = cliente.recvfrom(1024)

        print(resposta.decode("utf-8"))

        if mensagem.lower() == "sair":
            break
            