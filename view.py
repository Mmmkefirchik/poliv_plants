import pygame,model



display=pygame.display.set_mode([model.x,700])

plat1=pygame.image.load('sprites/flower1.png')
plat2=pygame.image.load('sprites/flower2.png')
water=pygame.image.load('sprites/water_drop.png')
def risovka ():
    display.fill([0, 0, 0])


    # pygame.draw.rect(display,[255,255,255],model.grani1,width=1)
    # pygame.draw.rect(display,[255,255,255],model.grani2,width=1)
    # pygame.draw.rect(display,[255,255,255],model.water2,width=1)

    water1_2 = pygame.transform.scale(water, [model.water2.width, model.water2.height])
    display.blit(water1_2, model.water2)

    plat1_2 = pygame.transform.scale(plat1, [model.grani1.width, model.grani1.height])
    display.blit(plat1_2,model.grani1)


    plat2_2 = pygame.transform.scale(plat2, [model.grani2.width, model.grani2.height])
    display.blit(plat2_2,model.grani2)








    pygame.display.flip()
