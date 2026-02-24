import pygame,random,time


x=250

grani1=pygame.Rect(0,700-x,x//2,x)
grani2=pygame.Rect(x//2,700-x,x//2,x)
water2=pygame.Rect(random.randint(0,x),0,random.randint(20,60),random.randint(12,12))


def change_screen_size ():
    global x,grani1,grani2,water2

    x = random.randint(100, 500)
    pygame.display.set_mode([x, 700])

    grani2.x = x // 2

    grani1.y=700-x
    grani2.y = 700 - x

    grani1.width=x//2
    grani2.width = x // 2

    grani1.height=x
    grani2.height=x

def watering_can ():




    water2.width = random.randint(0, x - 1)
    water2.height = random.randint(12, 12)
    # SDFGHJKLJHGFDFGHJKHGFDTGGTGDGXXFJZXCDFGHJHGFDCFGHJHGFDFCVGBHNJHGFDXCFVGBHJUYTRFVBNJUYTGFVBNUYGB

    water2.x = random.randint(0, x - water2.width)

    water2.bottom = 0


def the_journerey_of_a_drop():
    global x
    old_top=water2.top
    old_bottom=water2.bottom
    water2.y += 5


    if water2.bottom >= 700 and water2.top<700:

        prolet=water2.bottom-old_bottom
        nepogruzhonnaya_chast=water2.height-(water2.bottom+700)







        if prolet>=water2.bottom-700:
            x=x+water2.bottom-700

        if nepogruzhonnaya_chast>prolet:
            x=x+prolet

        if prolet>=700-old_top:
            prolet=700-old_top
            x=x+prolet









        pygame.display.set_mode([x, 700])
        print(x)








        










