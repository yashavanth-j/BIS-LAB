import numpy as np

print("Name: Yashavanth J Nayaka USN: 1BM25CS547")

GRID_SIZE = 5
ITERATIONS = 4

grid = np.zeros((GRID_SIZE, GRID_SIZE), dtype=int)

grid[2, 1:4] = 1

def update(grid):
    padded = np.pad(grid, 1)
    neighbors = np.zeros_like(grid)

    for i in range(3):
        for j in range(3):
            if (i, j) != (1, 1):
                neighbors += padded[
                    i:i + GRID_SIZE,
                    j:j + GRID_SIZE
                ]

    new_grid = ((neighbors == 3) |
               ((grid == 1) & (neighbors == 2)))

    return new_grid.astype(int)

print("\nInitial Grid:")
print(grid)

for it in range(1, ITERATIONS + 1):
    grid = update(grid)

    print(f"\nGeneration {it}:")
    print(grid)

print("\nSimulation Completed")
