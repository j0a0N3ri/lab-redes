import socket
import struct
import time

GRUPO = "230.0.0.1"
PORTA = 5002

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
ttl = struct.pack("b", 1)
sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)

print("[Multicast] Enviando avisos...")

for i in range(1, 6):
    mensagem = f"Aviso #{i}: aula começa em {6-i} minuto(s)!"
    sock.sendto(mensagem.encode(), (GRUPO, PORTA))
    print("[Multicast] Enviado:", mensagem)
    time.sleep(2)

sock.close()
