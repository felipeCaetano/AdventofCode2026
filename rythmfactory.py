from itertools import permutations, combinations_with_replacement

numbers = []

def ler_entrada():
    with open("microwave_in.txt", "r") as entrada:
        puzzle_input = entrada.read().split()
    return puzzle_input


def parse(entrada):
    for btns in permutations(entrada, 3):
        display = '0'
        for btn in btns:
            match btn:
                case '[1->9]':
                    display = str(int(display.replace("1", "9")))
                case '[*7]':
                    display = str(int(display) * 7)
                case '[oct]':
                    display = str(oct(int(display)))[2:]
                case '[0->9]':
                    display = str(int(display.replace("0", "9")))
                case '[3]':
                    if display == '0':
                        display = display.replace("0", "3")
                    else:
                        display += "3"
                case '[bksp]':
                    if display == '0':
                        pass
                    else:
                        display = display[:-1]
                        if len(display) == 0:
                            display = '0'
                case '[*9]':
                    display = str(int(display) * 9)
                case '[/2]':
                    display = str(int(display) // 2)
                case '[6]':
                    if display == '0':
                        display = display.replace("0", "6")
                    else:
                        display += "6"
        numbers.append(int(display))


def entrada_combines(entrada):
    for x in set(combinations_with_replacement(entrada, 3)):
        parse(x)


def main():
    entrada = ler_entrada()
    entrada_combines(entrada)
    print(sum(set(numbers)))


if __name__ == "__main__":
    main()