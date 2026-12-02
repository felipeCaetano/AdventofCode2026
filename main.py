#problem 1
import math
from collections import Counter


MAX_COUNT=3


def ler_entrada():
    with open("puzzleinput.txt", "r") as entrada:
        puzzle_input = entrada.read().splitlines()
    return puzzle_input


def contar_ids(entradas):
    return Counter(entradas)


def ordenar_ids(ids: Counter):
    return ids.most_common()


def fatiar_ids(ids: Counter, count, reverse=False):
    return ids[:count] if reverse else ids[-count:]


def multiplicar_ids(ids):
    ids = [int(item) for item, _ in ids]
    return math.prod(ids)



def main():
    entradas = ler_entrada()
    frequencias = contar_ids(entradas)
    ordenados = ordenar_ids(frequencias)
    maiores = fatiar_ids(ordenados, MAX_COUNT, True)
    resultado = multiplicar_ids(maiores)
    print(resultado)
    menores = fatiar_ids(ordenados, MAX_COUNT)
    resultado = multiplicar_ids(menores)
    print(resultado)


if __name__ == "__main__":
    main()