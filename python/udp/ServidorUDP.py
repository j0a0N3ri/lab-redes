import socket

HOST = "0.0.0.0"
PORTA = 5011

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as servidor:
    servidor.bind((HOST, PORTA))
    print(f"[UDP] Servidor aguardando mensagens na porta {PORTA}...")

    while True:
        dados, endereco = servidor.recvfrom(1024)

        mensagem = dados.decode("utf-8").strip()

        print(f"[UDP] Recebido de {endereco}: {mensagem}")

        if mensagem.lower() == "sair":
            servidor.sendto(
                "Encerrando conexão. Até mais!".encode("utf-8"),
                endereco
            )
            break

        resposta = f'Monitor responde: recebi sua mensagem -> "{mensagem}"'
        servidor.sendto(resposta.encode("utf-8"), endereco)

print("[UDP] Servidor encerrado.")
