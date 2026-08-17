import socket
import struct

GRUPO = "230.0.0.1"
PORTA = 5002

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("", PORTA))

mreq = struct.pack("4sl", socket.inet_aton(GRUPO), socket.INADDR_ANY)
sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

print("[Multicast] Aguardando mensagens...")

while True:
    dados, endereco = sock.recvfrom(1024)
    print("[Multicast] Recebido:", dados.decode())
    