import sys
import socket
import random
import time

if len(sys.argv) != 4:
    print("Usage: python esercizio.py <ip> <porta> <numero_pacchetti>")
    sys.exit(254)

ip = sys.argv[1]
porta = int(sys.argv[2])
npack = int(sys.argv[3])

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect((ip, porta))

for i in range(npack):
    # calcolo ritardo PRIMA dell'invio
    time_casuale_ms = random.randint(0, 100)              # 0..100 ms
    time_casuale = time_casuale_ms / 1000.0               # -> secondi
    print(f"Ritardo casuale di {time_casuale:.3f} secondi prima dell'invio del pacchetto {i+1}")
    time.sleep(time_casuale)                              

    packet = random.randbytes(1024)  # 1 KB
    s.send(packet)
    print(f"Inviato pacchetto {i+1}/{npack} a {ip}:{porta}")

s.close()
print("Tutti i pacchetti sono stati inviati.")