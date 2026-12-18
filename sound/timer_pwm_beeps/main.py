from machine import Pin, Timer, PWM
import time

buzzer = PWM(Pin(15)) 
timer_playtime = Timer()

def start_playing(frequency, duration_ms):
    timer_playtime.init(period=duration_ms, mode=Timer.ONE_SHOT, callback=lambda t:buzzer.deinit())
    buzzer.init(freq=frequency, duty_u16 = 3000)
    pass


for frequency in (800, 700, 852, 890):
    start_playing(frequency, 200)
    time.sleep(0.5)


