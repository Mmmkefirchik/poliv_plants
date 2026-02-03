import pygame




def controlling ():
    sobitie = pygame.event.get()

    for sobitie_now in sobitie:

        if sobitie_now.type==pygame.QUIT:
            exit()
