import machine
from machine import ADC, I2C, Pin
import time,socket
import lcd1602

temp_sensor = ADC(4) #Thermometer is hardcoded to ADC number 4


i2c = I2C(0,sda=Pin(20), scl=Pin(21), freq=100_000)
print([hex(i) for i in i2c.scan()])



screen = lcd1602.LCD1602(i2c,2,0)

timer = machine.Timer()


def read_temp():
    global temp_sensor
    
    value = temp_sensor.read_u16()
    voltage = value * (3.3 / 2 ** 16)
    temperature = 27 - (voltage - 0.706) / .001721
    
    return temperature

   
def function(t):
        temp = read_temp()
    
            
    #Pico Timer
    #timer.init(freq=0.5, mode = machine.Timer.PERIODIC, callback=function)
        

def scrolling_effect(text):
    for i in range (len(text)):
        display = text[i:i+16]
        print(display)
        display += ' ' * (16 - len(display))
        screen.setCursor(0,0)
        time.sleep(0.3)
        screen.print(display)
            
    
        

while True:
    time.sleep(0.5)
    temp = read_temp()
    rounded = round(temp,2)
    
    if temp < 16 :
        screen.clear()
        t1 = f'Temperature is {rounded} it is too cold'
        scrolling_effect(t1)
    
    elif temp > 25 :
        screen.clear()
        t2 = f'Temperature is {rounded} it is too hot'
        scrolling_effect(t2)
       
        
    elif 16 <= temp <= 25:
        screen.clear()    
        t3 = f'Temperature is {rounded} it is just right'
        scrolling_effect(t3)
        

