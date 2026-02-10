import pygame,model
from pygame import Surface

display=pygame.display.set_mode([model.x,700])

def risovka ():

    pygame.draw.rect(display,[255,255,255],model.grani1,width=1)
    pygame.draw.rect(display,[255,255,255],model.grani2,width=1)


    plat1=pygame.image.load('sprites/flower1.png')
    plat1_2 = pygame.transform.scale(plat1, [model.grani1.width, model.grani1.height])
    display.blit(plat1_2,model.grani1)

    plat2=pygame.image.load('sprites/flower2.png')
    plat2_2 = pygame.transform.scale(plat2, [model.grani2.width, model.grani2.height])
    display.blit(plat2_2,model.grani2)




    pygame.display.flip()
