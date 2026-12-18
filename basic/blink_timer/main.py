from machine import Pin, Timer

pin_led = Pin(25, mode = Pin.OUT)

timer_led = Timer(period=800, mode=Timer.PERIODIC, callback=lambda t:pin_led.toggle())

