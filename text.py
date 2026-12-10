
import random
import sys

import pygame

# 1. Initialize pygame
pygame.init()

# 2. Game settings
WIDTH = 600
HEIGHT = 400
BLOCK = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Snake Game")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 30)

# 3. Colors 
BLACK = (0, 0, 0)
pink = (255, 105, 180)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# 4. Snake starting position
snake = [(100, 100), (80, 100), (60, 100)]

# 5. Snake direction
dx = BLOCK
dy = 0

# 6. Food position
food = (
  random.randrange(0, WIDTH, BLOCK),
  random.randrange(0, HEIGHT, BLOCK)
)

score = 0
game_over = False


# 7. Display score
def show_score(score: int) -> None:
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))


# 8. Main game loop
while True:

    # Handle keyboard events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP and dy == 0:
                dx = 0
                dy = -BLOCK

            elif event.key == pygame.K_DOWN and dy == 0:
                dx = 0
                dy = BLOCK

            elif event.key == pygame.K_LEFT and dx == 0:
                dx = -BLOCK
                dy = 0

            elif event.key == pygame.K_RIGHT and dx == 0:
                dx = BLOCK
                dy = 0

            elif event.key == pygame.K_SPACE and game_over:
                snake = [(100, 100), (80, 100), (60, 100)]
                dx = BLOCK
                dy = 0
                score = 0
                game_over = False

                food = (
                    random.randrange(0, WIDTH, BLOCK),
                    random.randrange(0, HEIGHT, BLOCK)
                )

    if not game_over:

        # Calculate and validate the next head position
        head = (snake[0][0] + dx, snake[0][1] + dy)
        eating = head == food
        # The tail moves away on a normal move, so its current cell is
        # available unless the snake is about to eat.
        body = snake if eating else snake[:-1]

        # A collision ends the game before an invalid segment is inserted
        if (
            head[0] < 0
            or head[0] >= WIDTH
            or head[1] < 0
            or head[1] >= HEIGHT
            or head in body
        ):
            game_over = True
        else:
            # Move snake
            snake.insert(0, head)

            # Check food collision
            if eating:
                score += 10

                while food in snake:
                    food = (
                        random.randrange(0, WIDTH, BLOCK),
                        random.randrange(0, HEIGHT, BLOCK)
                    )
            else:
                snake.pop()

    # Draw background
    screen.fill(BLACK)

    # Draw snake
    for part in snake:
        pygame.draw.rect(
            screen,
            pink,
            (part[0], part[1], BLOCK, BLOCK)
        )

    # Draw food
    pygame.draw.rect(
        screen,
        RED,
        (food[0], food[1], BLOCK, BLOCK)
    )

    # Show score
    show_score(score)

    # Game over message
    if game_over:
        message = font.render(
            "GAME OVER! Press SPACE",
            True,
            WHITE
        )
        screen.blit(message, (120, 180))

    # Update display
    pygame.display.update()

    # Game speed
    clock.tick(5)
