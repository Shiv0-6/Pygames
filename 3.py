import pygame
pygame.init()
screen = pygame.display.set_mode(([500,450]),pygame.RESIZABLE)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running= False

    screen.fill((250,250,250))
    #pygame.draw.circle(screen,(),(x,y),radius)
    # pygame.draw.circle(screen,(10,0,250),(133,144),60)
    pygame.display.flip()


pygame.quite()