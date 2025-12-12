# Python program for Knight's tour problem using
# Warnsdorff's algorithm with visualization
import random
import matplotlib.pyplot as plt
import matplotlib.patches as patches

class Cell:
    def __init__(self, x, y):
        self. x = x
        self.y = y

N = 8

# Move pattern on basis of the change of
# x coordinates and y coordinates respectively
cx = [1, 1, 2, 2, -1, -1, -2, -2]
cy = [2, -2, 1, -1, 2, -2, 1, -1]

# function restricts the knight to remain within
# the 8x8 chessboard
def limits(x, y):
    return ((x >= 0 and y >= 0) and (x < N and y < N))

# Checks whether a square is valid and empty or not
def isempty(a, x, y):
    return (limits(x, y)) and (a[y * N + x] < 0)

# Returns the number of empty squares adjacent to (x, y)
def getDegree(a, x, y):
    count = 0
    for i in range(N):
        if isempty(a, (x + cx[i]), (y + cy[i])):
            count += 1
    return count

# Picks next point using Warnsdorff's heuristic.
# Returns false if it is not possible to pick next point.
def nextMove(a, cell):
    min_deg_idx = -1
    c = 0
    min_deg = (N + 1)
    nx = 0
    ny = 0

    # Try all N adjacent of (*x, *y) starting
    # from a random adjacent. Find the adjacent
    # with minimum degree.
    start = random.randint(0, 1000) % N
    for count in range(0, N):
        i = (start + count) % N
        nx = cell.x + cx[i]
        ny = cell.y + cy[i]
        c = getDegree(a, nx, ny)
        if ((isempty(a, nx, ny)) and c < min_deg):
            min_deg_idx = i
            min_deg = c

    # IF we could not find a next cell
    if (min_deg_idx == -1):
        return None

    # Store coordinates of next point
    nx = cell. x + cx[min_deg_idx]
    ny = cell. y + cy[min_deg_idx]

    # Mark next move
    a[ny * N + nx] = a[(cell.y) * N + (cell.x)] + 1

    # Update next point
    cell.x = nx
    cell.y = ny

    return cell

# displays the chessboard with all the legal knight's moves
def printA(a):
    for i in range(N):
        for j in range(N):
            print("%d\t" % a[j * N + i], end="")
        print()

# checks its neighbouring squares
# If the knight ends on a square that is one knight's move from the beginning square,
# then tour is closed
def neighbour(x, y, xx, yy):
    for i in range(N):
        if ((x + cx[i]) == xx) and ((y + cy[i]) == yy):
            return True
    return False

# Visualize the knight's tour
def visualizeTour(a, sx, sy, ex, ey, is_closed):
    fig, ax = plt.subplots(1, 1, figsize=(10, 10))
    
    # Draw chessboard
    for i in range(N):
        for j in range(N):
            color = 'white' if (i + j) % 2 == 0 else 'lightgray'
            square = patches.Rectangle((i, j), 1, 1, linewidth=1, 
                                       edgecolor='black', facecolor=color)
            ax.add_patch(square)
            
            # Add move numbers
            move_num = a[j * N + i]
            if move_num >= 0:
                ax.text(i + 0.5, j + 0.5, str(move_num + 1), 
                       ha='center', va='center', fontsize=12, fontweight='bold')
    
    # Draw the path
    path_x = []
    path_y = []
    
    # Create coordinate mapping
    coords = [None] * (N * N)
    for i in range(N):
        for j in range(N):
            if a[j * N + i] >= 0:
                coords[a[j * N + i]] = (i + 0.5, j + 0.5)
    
    # Draw lines connecting moves
    for i in range(len(coords) - 1):
        if coords[i] and coords[i + 1]:
            x1, y1 = coords[i]
            x2, y2 = coords[i + 1]
            ax.plot([x1, x2], [y1, y2], 'b-', linewidth=2, alpha=0.6)
            # Add arrow
            dx = x2 - x1
            dy = y2 - y1
            ax.arrow(x1, y1, dx * 0.7, dy * 0.7, head_width=0.15, 
                    head_length=0.1, fc='blue', ec='blue', alpha=0.6)
    
    # If closed tour, draw the closing line
    if is_closed and coords[0] and coords[-1]:
        x1, y1 = coords[-1]
        x2, y2 = coords[0]
        ax.plot([x1, x2], [y1, y2], 'r-', linewidth=2, alpha=0.6, linestyle='--')
        dx = x2 - x1
        dy = y2 - y1
        ax.arrow(x1, y1, dx * 0.7, dy * 0.7, head_width=0.15, 
                head_length=0.1, fc='red', ec='red', alpha=0.6)
    
    # Highlight start position with circle
    ax.add_patch(patches.Circle((sx + 0.5, sy + 0.5), 0.3, 
                                color='green', alpha=0.5, zorder=10))
    
    # Highlight end position with circle
    ax. add_patch(patches.Circle((ex + 0.5, ey + 0.5), 0.3, 
                                color='red', alpha=0.5, zorder=10))
    
    ax.set_xlim(0, N)
    ax.set_ylim(0, N)
    ax.set_aspect('equal')
    ax.invert_yaxis()
    
    title = "Knight's Closed Tour" if is_closed else "Knight's Open Tour"
    ax.set_title(title, fontsize=16, fontweight='bold')
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig(f'knights_tour_{"closed" if is_closed else "open"}.png', dpi=300, bbox_inches='tight')
    plt.show()

# Generates the legal moves using warnsdorff's heuristics for CLOSED tour
def findClosedTour():
    # Filling up the chessboard matrix with -1's
    a = [-1] * N * N

    # initial position
    sx = 4
    sy = 2

    # Current points are same as initial points
    cell = Cell(sx, sy)

    a[cell.y * N + cell.x] = 0  # Mark first move.

    # Keep picking next points using Warnsdorff's heuristic
    ret = None
    for i in range(N * N - 1):
        ret = nextMove(a, cell)
        if ret == None:
            return False, None, sx, sy, 0, 0

    # Check if tour is closed (Can end at starting point)
    if not neighbour(ret.x, ret.y, sx, sy):
        return False, None, sx, sy, 0, 0
    
    print("Closed Tour Found:")
    printA(a)
    return True, a, sx, sy, ret.x, ret.y

# Generates the legal moves using warnsdorff's heuristics for OPEN tour
def findOpenTour():
    # Filling up the chessboard matrix with -1's
    a = [-1] * N * N

    # initial position
    sx = 3
    sy = 2

    # Current points are same as initial points
    cell = Cell(sx, sy)

    a[cell.y * N + cell.x] = 0

    # Keep picking next points using Warnsdorff's heuristic
    ret = cell
    for i in range(N * N - 1):
        ret = nextMove(a, cell)
        if ret == None:
            return False, None, sx, sy, 0, 0

    print("Open Tour Found:")
    printA(a)
    return True, a, sx, sy, ret.x, ret.y

# Driver Code
if __name__ == '__main__':
    print("=" * 50)
    print("Knight's Tour - Closed Tour")
    print("=" * 50)
    
    # Find closed tour
    success = False
    while not success:
        success, board, sx, sy, ex, ey = findClosedTour()
    
    print("\nVisualizing Closed Tour...")
    visualizeTour(board, sx, sy, ex, ey, True)
    
    print("\n" + "=" * 50)
    print("Knight's Tour - Open Tour")
    print("=" * 50)
    
    # Find open tour
    success = False
    while not success:
        success, board, sx, sy, ex, ey = findOpenTour()
    
    print("\nVisualizing Open Tour...")
    visualizeTour(board, sx, sy, ex, ey, False)
    
    print("\nDone!  Check the generated PNG files.")