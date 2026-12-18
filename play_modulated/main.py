from machine import Pin, ADC, PWM, Timer
import time

pin_led = Pin(25, mode = Pin.OUT)
buzzer = PWM(Pin(15))  # Adjust pin for your board (e.g., GP15 on Pico)

tone_timer = Timer()

note_frequencies = [ 523.25, 587.33, 659.25, 698.46, 783.99, 880, 987.77, 1046.5 ]
# [500, 1500, 3000, 6000, 3638, 2206, 1338, 810, 492, 298, 180, 108, 80, 60, 30 ]
# [1500, 3000, 1819, 1103, 669, 405, 246, 149, 90, 54, 33, 20, 12, 7, 4, 2]
# [ 523.25, 587.33, 659.25, 698.46, 783.99, 880, 987.77, 1046.5 ]

duty_sequence = [500, 1800, 3800, 6000, 3638, 2206, 1338, 810, 492, 298, 180, 108, 80, 60, 30, 10 ]
# [8, 1100, 2000, 2605, 2901, 2978, 2800, 2500, 2281, 1869, 1433, 1012, 645, 370, 228, 256]
current_duty_seq = 0

def continue_playing(t):
    global current_duty_seq
    current_duty_seq += 1
    if current_duty_seq >= len(duty_sequence):
        buzzer.deinit()
        t.deinit()
    else:
        buzzer.duty_u16(duty_sequence[current_duty_seq])

    

def start_playing(frequency, duration_ms):
    # global flag_playing
    global current_duty_seq
    
    tone_timer.deinit()
    buzzer.init(freq=frequency, duty_u16=duty_sequence[0])
    current_duty_seq = 0
    tone_timer.init(period=int(duration_ms/len(duty_sequence)), mode=Timer.PERIODIC, callback=lambda t:continue_playing(t))
    
    # flag_playing = True
    
## start_playing(800, 400)
    
for f in note_frequencies:
    start_playing(int(f), 500)
    time.sleep(0.65)

    
    
    
