import pygame,model,random

pygame.time.set_timer(10001,10)
pygame.time.set_timer(10002,3000)

def controlling ():

    sobitie = pygame.event.get()

    for sobitie_now in sobitie:

        if sobitie_now.type==pygame.QUIT:
            exit()
        #
        # # if sobitie_now.type==pygame.KEYDOWN and sobitie_now.key==pygame.K_SPACE:
        #     model.change_screen_size()

        if sobitie_now.type==10001:
            model.the_journerey_of_a_drop()




        if sobitie_now.type==10002:
                model.watering_can()




