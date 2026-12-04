#problem 1
import math
from collections import Counter, OrderedDict
from typing import Dict

MAX_COUNT=3


def ler_entrada():
    with open("puzzleinput.txt", "r") as entrada:
        puzzle_input = list(entrada.read())
    return puzzle_input


def contar_ids(entradas):
    items = Counter(entradas).items()
    od = OrderedDict.fromkeys("rvbgyo")
    for char, freq in items:
        od[char] = freq
    return od


def ordenar_ids(ids: Counter):
    return ids.most_common()


def fatiar_ids(ids: Counter, count, reverse=False):
    return ids[:count] if reverse else ids[-count:]


def multiplicar_ids(ids):
    ids = [int(item) for item, _ in ids]
    return math.prod(ids)


def montar_programa(sequencia: Dict):
    programa = ""
    for char, count in sequencia.items():
        if count is not None:
            programa += char * count
    return programa

def program_count(program):
    idx = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    current = 'r'
    total = 0

    for c in program:
        dist = (idx[c] - idx[current]) % 6
        if dist == 0:
            dist = 6

        total += dist
        current = c

    return total

def main():
    entradas = ler_entrada()
    frequencias = contar_ids(entradas)
    # ordenados = ordenar_ids(frequencias)
    # maiores = fatiar_ids(ordenados, MAX_COUNT, True)
    # resultado = multiplicar_ids(maiores)
    # print(resultado)
    # menores = fatiar_ids(ordenados, MAX_COUNT)
    # resultado = multiplicar_ids(menores)
    programa = montar_programa(frequencias)
    distancia = program_count(programa)
    print(distancia)


if __name__ == "__main__":
    main()