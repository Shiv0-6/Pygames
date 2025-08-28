import pygame
# to close command properly - another module-4
from sys import exit
# start-initiate-1
pygame.init()
# screensize(width,heigh)-2-display surface
screen = pygame.display.set_mode((400,200),pygame.RESIZABLE)
# name
pygame.display.set_caption("Runner")
#clock-6
clock = pygame.time.Clock()
# [#-surface-imgplain etc-7-regular surface
# (w,h)-7
# -test_surface = pygame.Surface((100,200))
# color-8
# -test_surface.fill('red')]
# imortfiles-9
sky_surface = pygame.image.load('Sky.png')



# runforever
while True:
    # loop-3
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # disinit-1
            pygame.quit()
            # exit
            exit()


# disattach-7-blit-block image command(srface,position(8))
    # -screen.blit(test_surface,(200,100))
    # 91
    screen.blit(sky_surface,(200,100))


    # draw all our elements
    # update everthing
    pygame.display.update()
    # loop(frame/sec)-6
    clock.tick(60)