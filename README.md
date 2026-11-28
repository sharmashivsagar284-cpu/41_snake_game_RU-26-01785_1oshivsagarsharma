# 41_snaLanguage: Python 3 | Library: Pygame | Concepts: Loops, Lists, Coordinates, Functions
Introduction
This project is a classic Snake game built with Python and Pygame. The player controls a snake with the arrow keys on a 10 × 10 grid. The snake eats food to grow longer and score points. The game ends when the snake hits the wall or its own body.
Features
The game is played on a 10 × 10 grid, where x and y both go from 0 to 9. The snake starts as a single segment at (5, 5) and moves Right. It is stored as a list of (x, y) coordinates and moves one cell at a time.
When the snake eats food, the score increases by 10 and the length increases by 1. The first food is fixed at (7, 5) and the second at (0, 0), and after that the food appears at a random free cell.
The player controls the snake with the arrow keys, and an immediate reverse move is not allowed. Any invalid key is rejected with a message. When the snake hits a wall or itself, the game shows "Game Over" with the final score, and the player can press R to restart.ke_game_RU-26-01785_1oshivsagarsharma
