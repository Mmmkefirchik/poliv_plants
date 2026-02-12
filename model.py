import pygame,random


x=250

grani1=pygame.Rect(0,700-x,x//2,x)
grani2=pygame.Rect(x//2,700-x,x//2,x)
water2=pygame.Rect(random.randint(0,x),0-x,random.randint(20,60),random.randint(20,60))

def change_screen_size ():
    global x,grani1,grani2

    x = random.randint(100, 500)
    pygame.display.set_mode([x, 700])

    grani2.x = x // 2

    grani1.y=700-x
    grani2.y = 700 - x

    grani1.width=x//2
    grani2.width = x // 2

    grani1.height=x
    grani2.height=x







