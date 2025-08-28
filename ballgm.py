import pygame
import random

# Initialize Pygame
pygame.init()

# Set up the game window
WIDTH = 800
HEIGHT = 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Strikes on Border")

# Set up colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Set up the ball
BALL_RADIUS = 20
# ball_pos = [random.randint(BALL_RADIUS, WIDTH-BALL_RADIUS), 
            # random.randint(BALL_RADIUS, HEIGHT-BALL_RADIUS)]
ball_pos = [random.randint(23,45),
            random.randint(45,67)]
ball_vel = [random.randint(2, 6), random.randint(2, 6)]

# Set up the game loop
clock = pygame.time.Clock()
game_over = False
while not game_over:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
    
    # Move the ball
    ball_pos[0] += ball_vel[0]
    ball_pos[1] += ball_vel[1]
    
    # Bounce the ball off the borders
    if ball_pos[0] <= BALL_RADIUS or ball_pos[0] >= WIDTH - BALL_RADIUS:
        ball_vel[0] = -ball_vel[0]
    if ball_pos[1] <= BALL_RADIUS or ball_pos[1] >= HEIGHT - BALL_RADIUS:
        ball_vel[1] = -ball_vel[1]
    
    # Draw the screen
    win.fill(WHITE)
    pygame.draw.circle(win, RED, (ball_pos[0], ball_pos[1]), BALL_RADIUS)
    
    # Update the display
    pygame.display.update()
