##
## Measure ADC values using mux and play
##
from machine import Pin, ADC, PWM, Timer
import time

pin_mux_0 = Pin(5, mode = Pin.OUT)
pin_mux_1 = Pin(6, mode = Pin.OUT)
pin_mux_2 = Pin(7, mode = Pin.OUT)
adc_sensors = ADC(Pin(26))
pin_led = Pin(25, mode = Pin.OUT)
buzzer = PWM(Pin(15))  # Adjust pin for your board (e.g., GP15 on Pico)
tone_timer = Timer()

pin_button_a = Pin(19, Pin.IN, Pin.PULL_UP)
pin_button_b = Pin(20, Pin.IN, Pin.PULL_UP)

sensor_baseline_values = []

DEBOUNCE_MS = 100

flag_playing = False

note_frequencies = [ 523.25, 587.33, 659.25, 698.46, 783.99, 880, 987.77, 1046.5 ]

# def switch_mux(i_pos):
#     pin_mux_0.value(i_pos & 1)
#     pin_mux_1.value(i_pos & 2)
#     pin_mux_2.value(i_pos & 4)
#

def stop_playing():
    print("Stop playing")
    tone_timer.deinit()
    buzzer.deinit()
    # flag_playing = False
    pass

def start_playing(frequency, duration_ms):
    # global flag_playing
    tone_timer.deinit()
    buzzer.init(freq=frequency, duty_u16=550)
    tone_timer.init(period=duration_ms, mode=Timer.ONE_SHOT, callback=lambda t:stop_playing())
    # flag_playing = True

def read_adc(i_sensor):
    pin_mux_0.value(i_sensor & 1)
    pin_mux_1.value(i_sensor & 2)
    pin_mux_2.value(i_sensor & 4)
    # Maybe delay?
    return adc_sensors.read_u16()

last_press = time.ticks_ms()
def button_handler(pin):
    global last_press
    now = time.ticks_ms()
    if time.ticks_diff(now, last_press) > DEBOUNCE_MS:
        last_press = now
        print(f"Button pressed: {now}")
        start_playing(659, 200)

#####
# Init
#####
pin_button_a.irq(handler=button_handler, trigger=Pin.IRQ_RISING)
# pin_button_b.irq(handler=lambda x: print(x), trigger=Pin.IRQ_RISING)

# RUN #

while True:
    
    for frequency in note_frequencies:
        start_playing(int(frequency), 200)
        time.sleep(0.6)
        
    time.sleep(0.8)
#     
# #     start_playing(1000, 500)
# #     time.sleep(5)
# #     start_playing(800, 500)
# #     time.sleep(5)
# #     
#     continue

    
    
#     for i_mux in range(8):
#         sensor_baseline_values.append(read_adc(i_mux))
# 
#     
#     t1 = time.ticks_us()
#     for i in range(100):
#         for i_mux in range(8):
#             sensor_value = read_adc(i_mux)
#             sensor_delta = sensor_baseline_values[i_mux] - sensor_value
#             
#     t2 = time.ticks_us()
#     delta = t2 - t1
#     print(delta)
#     time.sleep(2)
    


