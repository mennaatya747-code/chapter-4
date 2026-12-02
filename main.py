
from collections import deque
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap


# Maze representation:
# # = Wall
# S = Start
# G = Goal
# . = Empty path

maze = [
    "S...#...",
    ".#.#.#..",
    ".#......",
    ".###.##.",
    "....#...",
    "##..#.#.",
    "...#...G"
]

ROWS = len(maze)
COLS = len(maze[0])

start = None
goal = None

for r in range(ROWS):
    for c in range(COLS):
        if maze[r][c] == "S":
            start = (r, c)
        elif maze[r][c] == "G":
            goal = (r, c)


# Possible movements: up, down, left, right
DIRECTIONS = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]


def get_neighbors(position):
    r, c = position
    neighbors = []

    for dr, dc in DIRECTIONS:
        nr = r + dr
        nc = c + dc

        if (0 <= nr < ROWS and
            0 <= nc < COLS and
            maze[nr][nc] != "#"):

            neighbors.append((nr, nc))

    return neighbors


def reconstruct_path(parent, end):
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = parent[current]

    return path[::-1]


# Breadth-First Search
def bfs():
    queue = deque([start])

    visited = {start}
    parent = {start: None}
    frames = []

    while queue:
        current = queue.popleft()

        frames.append((visited.copy(), current, []))

        if current == goal:
            path = reconstruct_path(parent, goal)
            frames.append((visited.copy(), None, path))
            return path, frames

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return None, frames


# Depth-First Search
def dfs():
    stack = [start]

    visited = {start}
    parent = {start: None}
    frames = []

    while stack:
        current = stack.pop()

        frames.append((visited.copy(), current, []))

        if current == goal:
            path = reconstruct_path(parent, goal)
            frames.append((visited.copy(), None, path))
            return path, frames

        for neighbor in reversed(get_neighbors(current)):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    return None, frames


# Animation function
def animate_search(frames, title):

    colors = [
        "white",       # 0: Empty
        "black",       # 1: Wall
        "lightblue",   # 2: Visited
        "orange",      # 3: Current position
        "limegreen",   # 4: Final path
        "red",         # 5: Start
        "blue",        # 6: Goal
    ]

    cmap = ListedColormap(colors)

    fig, ax = plt.subplots(figsize=(8, 6))

    def update(frame_number):
        visited, current, path = frames[frame_number]

        grid = [
            [1 if maze[r][c] == "#" else 0
             for c in range(COLS)]
            for r in range(ROWS)
        ]

        for r, c in visited:
            grid[r][c] = 2

        if path:
            for r, c in path:
                grid[r][c] = 4

        if current is not None:
            grid[current[0]][current[1]] = 3

        grid[start[0]][start[1]] = 5
        grid[goal[0]][goal[1]] = 6

        ax.clear()
        ax.imshow(grid, cmap=cmap, vmin=0, vmax=6)

        ax.set_title(title)
        ax.set_xticks(range(COLS))
        ax.set_yticks(range(ROWS))
        ax.set_xticks(
            [x - 0.5 for x in range(1, COLS)],
            minor=True
        )
        ax.set_yticks(
            [y - 0.5 for y in range(1, ROWS)],
            minor=True
        )
        ax.grid(which="minor", color="gray")

        ax.text(
            0.5, -0.12,
            "White: Empty | Black: Wall | Light Blue: Visited\n"
            "Orange: Current | Green: Path | Red: Start | Blue: Goal",
            transform=ax.transAxes,
            ha="center",
            fontsize=8
        )

    animation = FuncAnimation(
        fig,
        update,
        frames=len(frames),
        interval=400,
        repeat=False
    )

    return animation


# Main program
def main():

    print("===== Maze Solver =====")

    bfs_path, bfs_frames = bfs()
    dfs_path, dfs_frames = dfs()

    print("\nBFS Result:")
    if bfs_path:
        print("Path:", bfs_path)
        print("Path length:", len(bfs_path) - 1)
    else:
        print("No path found!")

    print("\nDFS Result:")
    if dfs_path:
        print("Path:", dfs_path)
        print("Path length:", len(dfs_path) - 1)
    else:
        print("No path found!")

    animations = []

    if bfs_frames:
        animations.append(
            animate_search(bfs_frames, "BFS - Shortest Path")
        )

    if dfs_frames:
        animations.append(
            animate_search(dfs_frames, "DFS - Any Valid Path")
        )

    plt.show()


if __name__ == "__main__":
    main()
