import pygame
import time
import ticcmd
import motoron
from time import sleep
from gpiozero import Button, LED

#define LED's and GPIO's
wled = LED (25)
gled = LED(8)
rled = LED(7)
#All LED's flash then off
gled.blink()
wled.blink()
rled.blink()
time.sleep(5)
gled.on()
wled.on()
rled.on()
time.sleep(3)
gled.off()
wled.off()
rled.off()
time.sleep(3)



#define Motoron to use I2C
mc = motoron.MotoronI2C()

#reset the controller, disable CRC, clear reset flag
mc.reinitialize()
mc.disable_crc()
mc.clear_reset_flag()

#LED verification of Motors initializing
rled.blink(.5, .5)
time.sleep(3)
rled.on()


# Initialize Pygame
pygame.init()

#Pygame LED verification
wled.blink(.5, .5)
time.sleep(3)
wled.on()



# Set up the joystick
pygame.joystick.init()
joystick = pygame.joystick.Joystick(0)
joystick.init()

#LED Verification of joystick loading properly
gled.blink(.5, .5)
time.sleep(3)
gled.on()
#time.sleep(5)

#All systems go - reset LED's
wled.blink(2, 2)
gled.blink(2, 2)
rled.blink(2, 2)
time.sleep(3)
wled.blink(.5, .5)
gled.blink(.5, .5)
rled.blink(.5, .5)
time.sleep(3)
wled.on()
rled.off()
gled.off()

       

def setup():
 # Configure motor 1
    mc.set_max_acceleration(1, 6400)
    mc.set_max_deceleration(1, 150)

    # Configure motor 2
    mc.set_max_acceleration(2, 6400)
    mc.set_max_deceleration(2, 150)

    # Configure motor 3
    mc.set_max_acceleration(3, 6400)
    mc.set_max_deceleration(3, 150)

def right():
    
    mc.set_speed(1, -500)
    mc.set_speed(2, 500)
    

def left():
    mc.set_speed(1, 500)
    mc.set_speed(2, -500)
    

def backward():
    mc.set_speed(1, -500)
    mc.set_speed(2, -500)
    

def forward():
    mc.set_speed(1, 500)
    mc.set_speed(2, 500)
        

def stop():
    mc.set_speed(1, 0)
    mc.set_speed(2, 0)
        

def cleanup():
    GPIO.cleanup()

if __name__ == '__main__':
    setup()
    try:
      #Defining button states
        button_a_pressed = False
        button_b_pressed = False
        button_x_pressed = False
        button_y_pressed = False
        button_4_pressed = False
        button_5_pressed = False
        button_8_pressed = False
        v_axis = 0.0
        h_axis = 0.0
        
        
        while True:
            for event in pygame.event.get():
                if event.type == pygame.JOYAXISMOTION:
                    h_axis = joystick.get_axis(0)
                    v_axis = joystick.get_axis(1)
                    
                        
                if event.type == pygame.JOYBUTTONDOWN:
                    
                    if joystick.get_button(0):  # A button
                        button_a_pressed = True
                        print('A button down')
                    elif joystick.get_button(1):  # B button
                        button_b_pressed = True
                        print ('B button down')
                    elif joystick.get_button(2):  # X button
                        button_x_pressed = True
                        print ('X button down')
                    elif joystick.get_button(3):  # Y button
                        button_y_pressed = True
                        print ('Y button down')
                    elif joystick.get_button(4):  # LB button
                        button_4_pressed = True
                        print ('LB button down')
                    elif joystick.get_button(5):  # LB button
                        button_5_pressed = True
                        print ('LB button down')
                    elif joystick.get_button(8):  # Select button
                        button_8_pressed = True
                        print ('Select button down')
                   
                        
                if event.type == pygame.JOYBUTTONUP:
                    if not joystick.get_button(0):  # A button
                        button_a_pressed = False
                        #print ('A button up')
                    if not joystick.get_button(1):  # B button
                        button_b_pressed = False
                        #print ('B button up')
                    if not joystick.get_button(2):  # X button
                        button_x_pressed = False
                        #print ('X button up')                    
                    if not joystick.get_button(3):  # Y button
                        button_y_pressed = False
                        #print ('Y button up')
                    if not joystick.get_button(4):  # LB button
                        button_4_pressed = False
                        #print ('RB button up')
                    if not joystick.get_button(5):  # RB button
                        button_5_pressed = False
                        #print ('LB button up')
                    if not joystick.get_button(8):  # Select button
                        button_8_pressed = False
                        #print ('Select button up')                    
                                       
                    
                        
                        
            if v_axis < -0.5:
                forward()
                print('Forward')
            elif v_axis > 0.5:
                backward()
                print('Back')
            if h_axis < -0.5:
                right()
                print('Left')
            elif h_axis > 0.5:
                left()
                print('Right')
                              
            else:
                
                stop()
            
            if button_a_pressed == True:# A button
                print('Blades Up')
                gled.off()
                wled.on()
                rled.blink(.5, .5)
                #time.sleep(3)
                
            elif button_b_pressed == True:  # B button
                print('Blades Down')
                gled.blink(1, 1)
                wled.on()
                rled.off()
                
            elif button_x_pressed == True:  # X button
                mc.set_speed(3, 600)
                rled.off()
                gled.on()
                wled.on()
                print('Starting Blades') 

            elif button_y_pressed == True:  # Y button
                mc.set_speed(1, 0)
                mc.set_speed(2, 0)
                mc.set_speed(3, 0)
                rled.blink()
                wled.off()
                gled.off()
                print('Stopping ALL Motors') 
            
            elif button_4_pressed == True:  # LB button
                print('Make LB do something cool')
            elif button_5_pressed == True:  # RB button
                print('Make RB do something cool')
            elif button_8_pressed == True:  # LB button
                print('Make Select do something cool')
            
            
            
            
            
    except KeyboardInterrupt:
        cleanup()
                    
 