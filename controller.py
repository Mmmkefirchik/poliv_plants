import pygame,model,random


def controlling ():
    sobitie = pygame.event.get()

    for sobitie_now in sobitie:

        if sobitie_now.type==pygame.QUIT:
            exit()

        if sobitie_now.type==pygame.KEYDOWN and sobitie_now.key==pygame.K_SPACE:

            model.x=random.randint(100,500)
            pygame.display.set_mode([model.x, 700])
