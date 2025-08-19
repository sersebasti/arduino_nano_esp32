from machine import ADC, Pin
from time import sleep

adc = ADC(Pin(1))  # A0 → GPIO 1
adc.atten(ADC.ATTN_11DB)      # per misurare fino a ~3.3 V
adc.width(ADC.WIDTH_12BIT)

while True:
    val = adc.read()
    volts = (val / 4095) * 3.3
    print(f"Lettura: {val} → {volts:.2f} V")
    sleep(1)