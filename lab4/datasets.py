from random import Random

KINDS = ("random", "sorted", "reverse", "nearly", "duplicates")


def dataset(kind, size, seed=None):
    """Создаёт тестовый список заданного вида и размера"""
    if type(size) is not int or size < 0:
        raise ValueError("Размер должен быть неотрицательным целым")
    rng = Random(seed)
    if kind == "random":
        return [rng.randint(-size, size) for _ in range(size)]
    if kind == "duplicates":
        return [rng.randrange(-2, 3) for _ in range(size)]
    values = list(range(size))
    if kind == "sorted":
        return values
    if kind == "reverse":
        return values[::-1]
    if kind == "nearly":
        for _ in range(max(1, size // 100) if size >= 2 else 0):
            i, j = rng.sample(range(size), 2)
            values[i], values[j] = values[j], values[i]
        return values
    raise ValueError("Неизвестный тип набора")
