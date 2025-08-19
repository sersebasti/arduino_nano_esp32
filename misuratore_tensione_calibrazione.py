from machine import ADC, Pin
from time import sleep

# Inizializza ADC (GPIO 1 → A0 su Arduino Nano ESP32)
adc = ADC(Pin(1))
adc.atten(ADC.ATTN_11DB)      # lettura fino a ~3.3V
adc.width(ADC.WIDTH_12BIT)   # risoluzione 12 bit (0–4095)

# 📥 Chiedi valore ADC e tensione reale all'utente
print("➡️ Applica una tensione nota al pin e premi invio")
input("Premi INVIO quando sei pronto a leggere il valore ADC... ")

val_adc_rilevato = adc.read()
print(f"📏 Valore ADC rilevato: {val_adc_rilevato}")

voltaggio_reale = float(input("🔧 Inserisci il valore di tensione misurato (in Volt): "))

# 🔬 Calcolo del fattore di calibrazione
fattore_calibrazione = voltaggio_reale / (val_adc_rilevato / 4095)
print(f"✅ Fattore di calibrazione calcolato: {fattore_calibrazione:.4f} V")

# 🔁 Loop di lettura ADC calibrata
while True:
    val = adc.read()
    volts = (val / 4095) * fattore_calibrazione
    print(f"Lettura: {val} → {volts:.3f} V")
    sleep(1)
