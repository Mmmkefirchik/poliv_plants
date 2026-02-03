import pygame,model
from pygame import Surface

display=pygame.display.set_mode([500,1000])
def risovka ():

    pygame.draw.rect(display,[255,255,255],model.grani1,width=1)
    pygame.draw.rect(display,[255,255,255],model.grani2,width=1)
    pygame.display.flip()
