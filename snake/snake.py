import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 640, 480
CELL_SIZE = 20
COLS, ROWS = WIDTH // CELL_SIZE, HEIGHT // CELL_SIZE

BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Greedy Snake")
clock = pygame.time.Clock()

snake = [(COLS // 2, ROWS // 2)]
direction = (1, 0)
food = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, 1):
                direction = (0, -1)
            elif event.key == pygame.K_DOWN and direction != (0, -1):
                direction = (0, 1)
            elif event.key == pygame.K_LEFT and direction != (1, 0):
                direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)

    head_x, head_y = snake[0]
    new_head = (head_x + direction[0], head_y + direction[1])
    
    # Wall collision or self collision
    if (new_head[0] < 0 or new_head[0] >= COLS or 
        new_head[1] < 0 or new_head[1] >= ROWS or 
        new_head in snake):
        pygame.quit()
        sys.exit()
    
    snake.insert(0, new_head)
    
    if new_head == food:
        food = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
        while food in snake:  # Ensure food doesn't spawn on snake
            food = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
    else:
        snake.pop()
    
    screen.fill(BLACK)
    
    for segment in snake:
        pygame.draw.rect(screen, GREEN, 
                        (segment[0] * CELL_SIZE, segment[1] * CELL_SIZE, 
                         CELL_SIZE, CELL_SIZE))
    
    pygame.draw.rect(screen, RED, 
                    (food[0] * CELL_SIZE, food[1] * CELL_SIZE, 
                     CELL_SIZE, CELL_SIZE))
    
    pygame.display.flip()
    clock.tick(10)