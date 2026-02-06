import pygame
import sys

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Setup the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mario Bros")

# Game loop
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(WHITE)  # Fill the background with white

    # Draw a rectangle to represent Mario
    pygame.draw.rect(screen, RED, (WIDTH // 2 - 25, HEIGHT // 2 - 25, 50, 50))

    pygame.display.flip()  # Update the display
    clock.tick(FPS)  # Maintain the FPS