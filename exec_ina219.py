from machine import Pin, I2C
from ina219 import INA219
import time

# inizializza I2C
i2c = I2C(0, scl=Pin(18), sda=Pin(21))

# inizializza sensore
ina = INA219(i2c)

# opzionale: puoi cambiare la calibrazione
# ina.set_calibration_32V_1A()
ina.set_calibration_16V_400mA()

while True:
    print("Bus Voltage: {:.3f} V".format(ina.bus_voltage))
    print("Shunt Voltage: {:.3f} V".format(ina.shunt_voltage))
    print("Current: {:.3f} mA".format(ina.current))
    print("-" * 30)
    time.sleep(1)
