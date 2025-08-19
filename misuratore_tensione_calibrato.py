from machine import ADC, Pin
from time import sleep

# Inizializza ADC (GPIO 1 → A0 su Arduino Nano ESP32)
adc = ADC(Pin(1))
adc.atten(ADC.ATTN_11DB)       # estende il range fino a 3.3V
adc.width(ADC.WIDTH_12BIT)    # 12 bit (0–4095)

# ⚙️ Fattore di calibrazione aggiornato (basato su 14.54 V @ 1046)
FATTORE_CALIBRAZIONE = 57.3396

print("🔧 Calibrazione fissa attiva. Lettura in corso...\n")

while True:
    val = adc.read()
    volts = (val / 4095) * FATTORE_CALIBRAZIONE
    print(f"Lettura: {val} → {volts:.2f} V")
    sleep(1)
