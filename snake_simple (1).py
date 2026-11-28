# Snake Game - PS 40
# Run game : python snake_simple.py
# Run tests: python snake_simple.py test

import random
import sys

GRID = 10      # grid 10 x 10
CELL = 50      # size of one box in pixels

# ----- game variables -----
snake = [(5, 5)]     # list of (x, y), first one is the head
direction = "R"      # R, L, U, D
score = 0
food = (7, 5)        # first food is fixed
food_count = 1       # how many foods have come till now
game_over = False


def reset_game():
    global snake, direction, score, food, food_count, game_over
    snake = [(5, 5)]
    direction = "R"
    score = 0
    food = (7, 5)
    food_count = 1
    game_over = False


def make_food():
    # 1st food = (7,5), 2nd food = (0,0), after that random
    global food_count
    food_count = food_count + 1
    if food_count == 2:
        return (0, 0)
    while True:
        x = random.randint(0, 9)
        y = random.randint(0, 9)
        if (x, y) not in snake:
            return (x, y)


def change_direction(key):
    global direction
    names = {"R": "Right", "L": "Left", "U": "Up", "D": "Down"}
    opposite = {"R": "L", "L": "R", "U": "D", "D": "U"}

    if key not in names:
        print("Invalid key. Use R, L, U or D.")
    elif key == opposite[direction]:
        print("Reverse move not allowed. Snake continues " + names[direction] + ".")
    else:
        direction = key


def move_snake():
    global score, food, game_over

    # find the new head position
    x, y = snake[0]
    if direction == "R":
        x = x + 1
    elif direction == "L":
        x = x - 1
    elif direction == "U":
        y = y - 1
    elif direction == "D":
        y = y + 1
    new_head = (x, y)

    # wall collision
    if x < 0 or x > 9 or y < 0 or y > 9:
        game_over = True
        print("Game Over! Wall hit at", new_head)
        print("Final score:", score)
        return

    # self collision (tail will move away, so we skip the last box)
    if new_head in snake[:-1]:
        game_over = True
        print("Game Over! Snake hit itself at", new_head)
        print("Final score:", score)
        return

    # move: add new head
    snake.insert(0, new_head)

    if new_head == food:
        # food eaten: do not remove tail, so length increases
        score = score + 10
        print("Food eaten at", new_head, "!")
        print("Score:", score, "| Length:", len(snake), "| Head:", new_head)
        food = make_food()
    else:
        snake.pop()     # remove tail
        print("Head:", new_head)


# ----- test cases -----
def run_test(moves):
    reset_game()
    for m in moves:
        change_direction(m)
        move_snake()
        if game_over:
            break


def run_all_tests():
    print("--- Test Case 1: R, R ---")
    run_test(["R", "R"])

    print("\n--- Test Case 2: R, R, R, R, R ---")
    run_test(["R", "R", "R", "R", "R"])

    print("\n--- Test Case 3: Invalid input ---")
    reset_game()
    print("(a) Key: X")
    change_direction("X")
    print("(b) Key: L (snake moving Right)")
    change_direction("L")

    print("\n--- Test Case 4: R, R, U, U ---")
    run_test(["R", "R", "U", "U"])
    print("Snake:", snake)
    print("Length:", len(snake), "| Head:", snake[0])


# ----- pygame part -----
def play_game():
    import pygame

    pygame.init()
    screen = pygame.display.set_mode((GRID * CELL, GRID * CELL))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 40)

    reset_game()
    running = True

    while running:
        # 1. take input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    change_direction("R")
                elif event.key == pygame.K_LEFT:
                    change_direction("L")
                elif event.key == pygame.K_UP:
                    change_direction("U")
                elif event.key == pygame.K_DOWN:
                    change_direction("D")
                elif event.key == pygame.K_r and game_over:
                    reset_game()      # press R to play again

        # 2. move snake
        if not game_over:
            move_snake()

        # 3. draw everything
        screen.fill((0, 0, 0))

        # food (red)
        pygame.draw.rect(screen, (255, 0, 0),
                         (food[0] * CELL, food[1] * CELL, CELL, CELL))

        # snake (green)
        for part in snake:
            pygame.draw.rect(screen, (0, 255, 0),
                             (part[0] * CELL, part[1] * CELL, CELL - 2, CELL - 2))

        # score
        text = font.render("Score: " + str(score), True, (255, 255, 255))
        screen.blit(text, (10, 10))

        # game over message
        if game_over:
            msg = font.render("Game Over! Final score: " + str(score), True, (255, 255, 0))
            msg2 = font.render("Press R to restart", True, (255, 255, 255))
            screen.blit(msg, (30, 220))
            screen.blit(msg2, (110, 260))

        pygame.display.update()
        clock.tick(4)     # speed: 4 moves per second

    pygame.quit()


# ----- start of program -----
if len(sys.argv) > 1 and sys.argv[1] == "test":
    run_all_tests()
else:
    play_game()
