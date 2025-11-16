import sys
import random
import pygame
from lithos_cipher.core import generate_slice

def main():
    pygame.init()
    size = 500  # Window/slice size
    screen = pygame.display.set_mode((size, size))
    pygame.display.set_caption("LithosCipher: Procedural Cryptographic Rock Explorer")
    
    seed = "my_secret_seed_123"
    z = 0
    x_offset = 0
    y_offset = 0
    clock = pygame.time.Clock()
    
    running = True
    needs_redraw = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    z += 1
                    needs_redraw = True
                elif event.key == pygame.K_DOWN:
                    z -= 1
                    needs_redraw = True
                elif event.key == pygame.K_LEFT:
                    x_offset -= 10
                    needs_redraw = True
                elif event.key == pygame.K_RIGHT:
                    x_offset += 10
                    needs_redraw = True
                elif event.key == pygame.K_w:  # W for up in y (forward)
                    y_offset += 10
                    needs_redraw = True
                elif event.key == pygame.K_s:  # S for down in y (backward)
                    y_offset -= 10
                    needs_redraw = True
                elif event.key == pygame.K_SPACE:
                    seed = f"seed_{random.randint(0, 1000000)}"
                    needs_redraw = True
        
        if needs_redraw:
            slice_data = generate_slice(seed, size, z, x_offset, y_offset)
            surface = pygame.surfarray.make_surface(slice_data)
            screen.blit(surface, (0, 0))
            pygame.display.flip()
            needs_redraw = False
        
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
