import network
import time
import socket
from machine import ADC, Pin

# === ⚙️ CONFIGURAZIONE WI-FI ===
ssid = "Vodafone-E34013225"
password = "Merca1!tello"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

# 🔁 Se già connesso, disconnetti prima
if wlan.isconnected():
    print("🔌 Disconnessione Wi-Fi esistente...")
    wlan.disconnect()
    time.sleep(1)

print("📡 Connessione al Wi-Fi...")
wlan.connect(ssid, password)

# ⏳ Attendi connessione con timeout
retry = 0
while not wlan.isconnected() and retry < 10:
    print("⏳ Tentativo di connessione...", retry + 1)
    time.sleep(1)
    retry += 1

# ⚠️ Se fallisce, esci
if not wlan.isconnected():
    print("❌ Connessione fallita. Riavvia o controlla le credenziali.")
    raise SystemExit

# ✅ Connessione riuscita
ip_address = wlan.ifconfig()[0]
print("✅ Connesso! IP:", ip_address)

# === ⚙️ CONFIGURAZIONE ADC ===
adc = ADC(Pin(1))  # GPIO1 → A0
adc.atten(ADC.ATTN_11DB)
adc.width(ADC.WIDTH_12BIT)

# 🔧 Calibrazione fissa basata su misura reale
FATTORE_CALIBRAZIONE = 57.4737

def leggi_tensione():
    val = adc.read()
    volts = (val / 4095) * FATTORE_CALIBRAZIONE
    return volts

# === 🌐 SERVER HTTP ===
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
s = socket.socket()
s.bind(addr)
s.listen(1)

print("🌍 Server HTTP attivo su porta 80")
print("🛑 Vai a http://{}/stop per fermarlo!".format(ip_address))

running = True  # flag per fermare il loop

while running:
    cl, addr = s.accept()
    print("🌐 Richiesta da", addr)
    request = cl.recv(1024)
    request_str = request.decode()

    if "GET /voltage" in request_str:
        valore = leggi_tensione()
        response = (
            'HTTP/1.1 200 OK\r\n'
            'Content-Type: application/json\r\n\r\n'
            f'{{"name": "arduino", "voltage": {valore:.2f}}}'
        )

    elif "GET /stop" in request_str:
        response = (
            'HTTP/1.1 200 OK\r\n'
            'Content-Type: text/plain\r\n\r\n'
            '🛑 Server arrestato su richiesta.'
        )
        running = False  # uscita dal loop

    else:
        response = (
            'HTTP/1.1 404 Not Found\r\n'
            'Content-Type: text/plain\r\n\r\n'
            'Endpoint non trovato.'
        )

    cl.send(response)
    cl.close()

print("🔌 Server HTTP arrestato. Puoi ora usare Thonny senza blocchi.")
