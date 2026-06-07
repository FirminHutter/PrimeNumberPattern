import math
import numpy as np
from PIL import Image


def simple_sieve(limit: int):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False

    for p in range(2, int(math.isqrt(limit)) + 1):
        if sieve[p]:
            sieve[p * p::p] = False

    return np.flatnonzero(sieve)


def segmented_prime_blocks(max_n: int, block_size: int = 1_000_000):
    base_primes = simple_sieve(math.isqrt(max_n) + 1)

    for start in range(0, max_n + 1, block_size):
        end = min(start + block_size, max_n + 1)

        block = np.ones(end - start, dtype=bool)

        if start == 0:
            block[:2] = False

        for p in base_primes:
            first = max(p * p, ((start + p - 1) // p) * p)

            if first < end:
                block[first - start:end - start:p] = False

        yield start, block


def generate_walk_image(width, height, max_number, block_size, output):
    print("\nCréation image...")

    # Image en palette :
    # 0 = blanc
    # 1 = noir
    # 2 = rouge
    img = np.zeros((height, width), dtype=np.uint8)

    # Départ dans le premier quart en haut à gauche
    x = width // 4
    y = height // 4

    start_x = x
    start_y = y

    directions = [
        (0, -1),  # haut
        (1, 0),   # droite
        (0, 1),   # bas
        (-1, 0)   # gauche
    ]

    direction = 0

    print("Calcul et dessin...\n")

    for start, primes in segmented_prime_blocks(max_number, block_size):
        for i, is_prime in enumerate(primes):
            n = start + i

            if n == 0:
                continue

            dx, dy = directions[direction]
            x += dx
            y += dy

            # Dessine chaque point parcouru en noir
            if 0 <= x < width and 0 <= y < height:
                img[y, x] = 1

            # Tourne à droite si nombre premier
            if is_prime:
                direction = (direction + 1) % 4

            if n % 1_000_000 == 0:
                print(f"{n:,} / {max_number:,}")

    # Marquer le point zéro en rouge à la fin
    for dx in range(-3, 4):
        for dy in range(-3, 4):
            px = start_x + dx
            py = start_y + dy

            if 0 <= px < width and 0 <= py < height:
                img[py, px] = 2

    print("\nSauvegarde image...")

    pil_img = Image.fromarray(img, mode="P")

    palette = [
        255, 255, 255,  # 0 = blanc
        0, 0, 0,        # 1 = noir
        255, 0, 0       # 2 = rouge
    ]

    palette += [0, 0, 0] * (256 - 3)

    pil_img.putpalette(palette)
    pil_img.save(output)

    print(f"\nImage sauvegardée : {output}")


print("\n=== PRIME TURN WALK - VERSION OPTIMISÉE MÉMOIRE ===\n")

width = int(input("image width : "))
height = int(input("image height : "))
max_number = int(input("Maximum number to test : "))

block_size_input = 1000000

block_size = int(block_size_input)

output = input("Name of the file : ")

if not output.endswith(".png"):
    output += ".png"

generate_walk_image(
    width=width,
    height=height,
    max_number=max_number,
    block_size=block_size,
    output=output
)
