import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sneaky Snake")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
EYE_COLOR = (0, 0, 0)

BLOCK_SIZE = 20

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

def draw_message_multiline(msg, color, pos, line_height=40):
    lines = msg.strip().split('\n')
    x, y = pos
    for i, line in enumerate(lines):
        mesg = font.render(line, True, color)
        win.blit(mesg, (x, y + i * line_height))

game_over_msg = """
GAME OVER!
1) Play Again (C)
2) Quit (Q)
"""

def draw_snake(snake_list):
    for i, part in enumerate(snake_list):
        x, y = part
        pygame.draw.rect(win, GREEN, [x, y, BLOCK_SIZE, BLOCK_SIZE])
        if i == len(snake_list) - 1:
            eye_size = BLOCK_SIZE // 5
            eye_x1 = x + eye_size
            eye_y1 = y + eye_size
            eye_x2 = x + BLOCK_SIZE - 2 * eye_size
            eye_y2 = y + eye_size
            pygame.draw.circle(win, EYE_COLOR, (eye_x1, eye_y1), eye_size)
            pygame.draw.circle(win, EYE_COLOR, (eye_x2, eye_y2), eye_size)

def game_loop():
    game_over = False
    game_close = False

    x1 = WIDTH // 2
    y1 = HEIGHT // 2

    x1_change = 0
    y1_change = 0

    snake_List = []
    Length_of_snake = 1

    foodx = round(random.randrange(0, WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
    foody = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE

    while not game_over:

        while game_close:
            win.fill(BLACK)
            draw_message_multiline(game_over_msg, RED, [WIDTH // 6, HEIGHT // 3])
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -BLOCK_SIZE
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = BLOCK_SIZE
                    x1_change = 0

        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_close = True

        x1 += x1_change
        y1 += y1_change
        win.fill(BLACK)
        pygame.draw.rect(win, RED, [foodx, foody, BLOCK_SIZE, BLOCK_SIZE])

        snake_Head = [x1, y1]
        snake_List.append(snake_Head)

        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        draw_snake(snake_List)

        pygame.display.update()

        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
            foody = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
            Length_of_snake += 1

        clock.tick(10)

    pygame.quit()
    quit()

game_loop()