# линейный конгруэнтный метод (не подходит для криптографии) https://xakep.ru/2005/01/19/25259/
next_value = 1

def srand(seed: int):
    global next_value
    next_value = seed

def rand() -> int:
    global next_value
    a = 1664525
    m = 1013904223
    c = 2 ** 32
    next_value = (a * next_value + c) % m
    return next_value


def rand_between(a: int, b: int) -> int:
    value = rand()
    return (a + value % b) % b

def main():
    print(rand_between(1, 3))


if __name__ == '__main__':
    main()
