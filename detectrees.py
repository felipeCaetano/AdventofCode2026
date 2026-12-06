import math
from itertools import combinations


TREE = "#"
GROUND = "."
tree_locs = []


def ler_entrada():
    with open("puzzleinput.txt", "r") as entrada:
        puzzle_input = list(entrada.read().splitlines())
    return puzzle_input


def locate_trees(entrada):
    for line_idx, a_line in enumerate(entrada):
        line = a_line
        for col_idx, tile in enumerate(line):
            if tile == TREE:
                tree_locs.append((line_idx, col_idx))


def calculate_distances():
    total = 0

    for x, y in tree_locs:
        for px, py in tree_locs:
            if (x, y) == (px, py):
                continue

            dx = px - x
            dy = py - y

            # Rotação de 90 graus
            for rx, ry in [(-dy, dx), (dy, -dx)]:
                terceiro = (px + rx, py + ry)
                quarto = (x + rx, y + ry)

                if terceiro in tree_locs and quarto in tree_locs:
                    total += 1

        # Cada quadrado é encontrado 4 vezes
    return total // 8


def main():
    entrada = ler_entrada()
    locate_trees(entrada)
    squares = calculate_distances()
    print(squares)

if __name__ == "__main__":
    main()