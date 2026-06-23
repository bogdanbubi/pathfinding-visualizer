import pygame
import utils
from utils import make_grid, draw
from algorithms import astar

WIDTH = 800
WIN = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("Path Finding Visualizer")

def main():
    rows = 25
    grid = make_grid(rows, WIDTH)

    start = None
    end = None

    run = True

    while run:
        draw(WIN, grid, rows, WIDTH)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            # click logic (simplu)
            if pygame.mouse.get_pressed()[0]:  # left click
                pos = pygame.mouse.get_pos()
                row = pos[0] // (WIDTH // rows)
                col = pos[1] // (WIDTH // rows)
                node = grid[row][col]

                if not start:
                    start = node
                    start.make_start()
                elif not end and node != start:
                    end = node
                    end.make_end()
                elif node != end and node != start:
                    node.make_barrier()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and start and end:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)

                    astar(lambda: draw(WIN, grid, rows, WIDTH), grid, start, end)

                if event.key == pygame.K_c:
                    start = None
                    end = None
                    grid = make_grid(rows, WIDTH)

    pygame.quit()

if __name__ == "__main__":
    main()