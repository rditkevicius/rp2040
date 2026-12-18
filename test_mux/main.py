from machine import Pin, ADC
import time

pin_mux_0 = Pin(10, mode = Pin.OUT)
pin_mux_1 = Pin(11, mode = Pin.OUT)
pin_mux_2 = Pin(12, mode = Pin.OUT)

adc_sensors = ADC(Pin(26))

def read_adc(i_sensor):
    """
    Nuskaito per mux plika atitinkamo pino reiksme (0...65535)
    @i_sensor: nuo 0b000 iki 0b111
    """
    pin_mux_0.value(i_sensor & 1)
    pin_mux_1.value(i_sensor & 2)
    pin_mux_2.value(i_sensor & 4)
    # Maybe delay?
    return adc_sensors.read_u16()

def get_v(value):
    """
    Konvertuoja ADC reikme (0...65535) i itampa
    """
    return round(value*3.3/65535.0, 3)

while True:
    
    print(
        get_v(read_adc(0b000)),
        get_v(read_adc(0b001)),
        get_v(read_adc(0b010)))
    
    
    # Palaukti 1 sek.
    time.sleep(1)
    
