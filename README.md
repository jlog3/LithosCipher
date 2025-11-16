# LithosCipher

LithosCipher is a Python project that programmatically generates an arbitrarily large, consistent 3D "rock" structure using a seed and cryptographic hashing (SHA-256). The rock features heterogeneous mineral composition, making it procedurally infinite yet deterministic—query any point in space without generating the entire structure. This fuses procedural generation (like in simulations or games) with cryptography for tamper-resistance and uniqueness.

Inspired by a dream concept, it's distinct from QR codes or other data encodings; it's more like an endless, verifiable digital geology. Applications could include unique digital assets, simulations, or even cryptographic proofs, but it's primarily an exploratory idea.

## Features
- **Infinite Structure**: Generate points on-the-fly; no memory limits for size.
- **Cryptographic Consistency**: Same seed always yields the same rock; unpredictable without the seed.
- **Heterogeneous Minerals**: Points are assigned types like void, quartz, feldspar, mica, or gold based on hash thresholds.
- **Interactive Explorer**: Use Pygame to browse 2D slices, pan, and switch seeds.
- **Visualization**: Optional Matplotlib for static 2D plots.

## Installation
1. Clone the repo:
git clone https://github.com/yourusername/LithosCipher.git
cd LithosCipher

2. Install dependencies (Python 3.8+ required):
pip install -r requirements.txt


## Usage

### Interactive Explorer (Pygame)
Run the Pygame app to explore the rock interactively:

python apps/explorer.py
- **Controls**:
  - Arrow Up/Down: Change Z-layer.
  - Left/Right: Pan X-offset.
  - W/S: Pan Y-offset.
  - Space: Generate a new random seed.
  - Quit: Close the window.

### Static Visualization (Matplotlib)
For a non-interactive 2D slice:

python apps/visualize.py
- Customize seed, size, etc., in the script.

### Core Usage (As a Module)
Import and use the core functions in your own scripts:
```python
from lithos_cipher.core import get_mineral_type

seed = "my_secret_seed"
mineral = get_mineral_type(seed, x=10, y=20, z=30)
print(mineral)  # e.g., 'quartz'

```

Customization

Minerals: Edit thresholds and types in core.py to add more (e.g., diamonds, obsidian).
Density: Adjust probability ranges for rarity.
Extensions: Add 3D rendering (e.g., with VTK), spatial smoothing (Perlin noise), or export to STL for 3D printing finite chunks.

Dependencies
See requirements.txt. Includes numpy, pygame, and optionally matplotlib.
License
MIT License. Feel free to fork and experiment!
Contributing
Pull requests welcome! Ideas: 4D time-evolution, web app version, or crypto integrations (e.g., NFT rocks).
