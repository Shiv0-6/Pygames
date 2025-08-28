import pygame
import random

pygame.init()

# Window dimensions
width = 1200
height = 700

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
blue = (50, 153, 213)
yellow = (255,255,0)

# Create window
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("DINO GAME")

# Load images
dino_img = pygame.image.load("dino.png")
pygame.freetype.get_default_resolution()
cactus_img = pygame.image.load("cactus.png")

# Scale images
dino_img = pygame.transform.scale(dino_img, (120, 120))
cactus_img = pygame.transform.scale(cactus_img, (50, 89))

# Set clock
clock = pygame.time.Clock()

def gameLoop():
    game_over = False
    game_close = False

    # Dino properties
    dino_x = 40
    dino_y = 300
    dino_y_change = 0

    # Cactus properties
    cactus_x = width
    cactus_y = 300
    cactus_speed = 5

    # Score
    score = 0
    font = pygame.font.SysFont(None, 30)

    while not game_over:

        while game_close == True:
            screen.fill(black)
            font_style = pygame.font.SysFont(None, 50)
            # Display message on multiple lines
            message1 = font_style.render("You Lost Shiva! Press Q-Quit or C-Play Again", True, red)
            message2 = font_style.render("hava a try ", True, red)
            screen.blit(message1, [width/6, height/3])
            screen.blit(message2, [width/6, height/3 + 50])


            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    dino_y_change = -10
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_SPACE:
                    dino_y_change = 10

        # Move dino up or down
        dino_y += dino_y_change

        # Check for top and bottom boundaries
        if dino_y < 0:
            dino_y = 0
        elif dino_y > height - 150:
            dino_y = height - 150

        # Move cactus left
        cactus_x -= cactus_speed

        # Reset cactus position and update score
        if cactus_x < -60:
            cactus_x = width
            score += 1

        # Update score display
        score_display = font.render("Score: " + str(score), True, black)

        # Draw objects on screen
        screen.fill(yellow)
        screen.blit(dino_img, (dino_x, dino_y))
        screen.blit(cactus_img, (cactus_x, cactus_y))
        screen.blit(score_display, (10, 10))

        # Check for collision
        if dino_x + 150 > cactus_x and dino_x < cactus_x + 60:
            if dino_y + 150 > cactus_y:
                game_close = True

        pygame.display.update()
        clock.tick(60)

    pygame.quit()
    quit()

gameLoop()