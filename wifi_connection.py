import network
import time

ssid = "Galaxy A32 5GF950"
password = "mercatello"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)

while not wlan.isconnected():
    print("Connessione in corso...")
    time.sleep(1)

print("✅ Connesso!")
print("📄 Configurazione rete:", wlan.ifconfig())