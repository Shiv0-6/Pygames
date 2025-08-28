import pygame
from pygame.locals import*
pygame.init()
surface=pygame.display.set_mode((400,300))
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

    color =(0,0,255)
    surface.fill(color)
    pygame.draw.rect(surface,(54,34,56),[4,4,44,54],65)
    #pygame.draw.rect(surfac,color,[pos,dim],widthv )
    pygame.display.flip()
    