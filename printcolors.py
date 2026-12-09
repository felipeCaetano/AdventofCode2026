

def ler_entrada():
    with open("tags.txt", "r") as entrada:
        puzzle_input = list(entrada.read().splitlines())
    return puzzle_input


def testar_entradas(entrada):
    soma = 0
    for tag in entrada:
        for c in range(1, len(tag)+1):
            slots = [None] * c
            for i, char in enumerate(tag):
                if char != "?":
                    if not slots[i%c]:
                        slots[i % c] = char
                    else:
                        if slots[i % c] == char:
                            continue
                        break
            else:
                soma += c
                break
    return soma


def get_linebarcode():
    with open("tags.txt", "r") as entrada:
        puzzle_input = "".join(entrada.read().splitlines())
    return puzzle_input


def testar_entradas_linear(entrada):
    soma = 0
    for c in range(1, len(entrada)+1):
        slots = [None] * c
        for i, char in enumerate(entrada):
            if char != "?":
                if not slots[i%c]:
                    slots[i % c] = char
                else:
                    if slots[i % c] == char:
                        continue
                    break
        else:
            soma += c
            break
    return soma


def main():
    # entrada = ler_entrada()
    # soma = testar_entradas(entrada)
    # print(soma)
    entrada = get_linebarcode()
    soma = testar_entradas_linear(entrada)
    print(soma)

if __name__ == "__main__":
    main()