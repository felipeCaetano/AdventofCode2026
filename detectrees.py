import math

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
    dist_a = 0
    dist_b = 0
    squares = 0
    for idx, tree in enumerate(tree_locs):
        for idy, nxt_tree in enumerate(tree_locs[idx+1:]):
            if dist_a != dist_b:
                dist_a = dist_b = 0
                continue
            dist = math.sqrt((nxt_tree[0] - tree[0])**2 + ((nxt_tree[1] - tree[1])**2))
            if idy == 0:
                dist_a = dist_b = dist
            else:
                dist_a = dist
            if idy == 3:
                break
        else:
            squares += 1
    return squares % 3



def main():
    entrada = ler_entrada()
    locate_trees(entrada)
    squares = calculate_distances()
    print(squares)

if __name__ == "__main__":
    main()