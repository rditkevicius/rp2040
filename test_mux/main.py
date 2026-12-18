from machine import Pin, ADC
import time

pin_mux_0 = Pin(10, mode = Pin.OUT)
pin_mux_1 = Pin(11, mode = Pin.OUT)
pin_mux_2 = Pin(12, mode = Pin.OUT)

adc_sensors = ADC(Pin(26))

def read_adc(i_sensor):
    pin_mux_0.value(i_sensor & 1)
    pin_mux_1.value(i_sensor & 2)
    pin_mux_2.value(i_sensor & 4)
    # Maybe delay?
    return adc_sensors.read_u16()

def read_v(i_sensor):
    return round(read_adc(i_sensor)*3.3/65535.0, 3)

while True:
    
    print(
        read_v(0b000),
        read_v(0b001),
        read_v(0b010))
    
    time.sleep(1)
    
