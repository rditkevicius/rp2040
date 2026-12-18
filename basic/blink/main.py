from machine import Pin
import time

pin_led = Pin(25, mode = Pin.OUT)

while True:
    
    pin_led.toggle()
    
    time.sleep(0.8)
    
