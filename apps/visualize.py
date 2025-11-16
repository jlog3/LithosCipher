import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from lithos_cipher.core import get_mineral_type, MINERAL_COLORS

def visualize_2d_slice(seed, size=100, z=0):
    """
    Visualize a 2D slice of the rock at a fixed z with colored minerals.
    """
    # Mineral to index mapping
    mineral_map = {k: i for i, k in enumerate(MINERAL_COLORS.keys())}
    # Custom colormap
    cmap = ListedColormap(list(MINERAL_COLORS.values()))
    
    grid = np.zeros((size, size), dtype=int)
    for x in range(size):
        for y in range(size):
            mineral = get_mineral_type(seed, x, y, z)
            grid[x, y] = mineral_map[mineral]
    
    plt.imshow(grid, cmap=cmap, origin='lower')
    plt.title(f"2D Slice of Heterogeneous Rock (Seed: {seed}, Z={z})")
    plt.xlabel("X")
    plt.ylabel("Y")
    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor=color, label=label) for label, color in MINERAL_COLORS.items()]
    plt.legend(handles=legend_elements, bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.show()

if __name__ == "__main__":
    seed = "my_secret_seed_123"  # Change this to any string for different rocks
    visualize_2d_slice(seed, size=50, z=0)
    
    # To query a specific point:
    print(get_mineral_type(seed, 10, 20, 30))  # Consistent across runs
