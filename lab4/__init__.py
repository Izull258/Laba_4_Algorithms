def _integers(a, b):
    """Проверяет, что оба аргумента целые, и возвращает их модули"""
    if type(a) is not int or type(b) is not int:
        raise TypeError("Ожидались два целых числа")
    return abs(a), abs(b)


def gcd_iter(a, b):
    """Находит наибольший общий делитель двух чисел с помощью цикла"""
    a, b = _integers(a, b)
    while b:
        a, b = b, a % b
    return a


def gcd_rec(a, b):
    """Находит наибольший общий делитель двух чисел с помощью рекурсии"""
    def visit(x, y):
        """Заменяет пару чисел делителем и остатком, пока остаток не станет нулём"""
        return visit(y, x % y) if y else x

    return visit(*_integers(a, b))


def _items(values, key):
    """Составляет пары из ключа сортировки и исходного элемента списка"""
    if not isinstance(values, list):
        raise TypeError("Ожидался список")
    return [(key(value) if key is not None else value, value) for value in values]


def insertion_sort(values, key=None):
    """Возвращает копию списка, отсортированную методом вставок"""
    items = _items(values, key)
    for i in range(1, len(items)):
        item = items[i]
        j = i
        while j and item[0] < items[j - 1][0]:
            items[j] = items[j - 1]
            j -= 1
        items[j] = item
    return [value for _, value in items]


def merge_sort(values, key=None):
    """Возвращает копию списка, отсортированную методом слияния"""
    def merge(items):
        """Делит список пополам, сортирует половины и сливает их по ключу"""
        if len(items) < 2:
            return items
        mid = len(items) // 2
        left, right = merge(items[:mid]), merge(items[mid:])
        i = j = 0
        result = []
        while i < len(left) and j < len(right):
            if right[j][0] < left[i][0]:
                result.append(right[j])
                j += 1
            else:
                result.append(left[i])
                i += 1
        return result + left[i:] + right[j:]

    return [value for _, value in merge(_items(values, key))]


class Stack:
    def __init__(self):
        """Создаёт пустой стек"""
        self._data = []

    def push(self, value):
        """Кладёт элемент на вершину стека"""
        self._data.append(value)

    def pop(self):
        """Снимает верхний элемент со стека и возвращает его"""
        return self._data.pop()

    def peek(self):
        """Возвращает верхний элемент, оставляя его в стеке"""
        return self._data[-1]

    def __len__(self):
        """Возвращает количество элементов в стеке"""
        return len(self._data)


def quickselect(values, k):
    """Находит элемент с индексом k в порядке возрастания, считая с нуля"""
    if not isinstance(values, list) or type(k) is not int:
        raise TypeError("Ожидались список и целочисленный индекс")
    if not 0 <= k < len(values):
        raise IndexError(k)
    items = values.copy()
    lo, hi = 0, len(items)
    while True:
        pivot = items[(lo + hi) // 2]
        lower = cursor = lo
        upper = hi
        while cursor < upper:
            if items[cursor] < pivot:
                items[lower], items[cursor] = items[cursor], items[lower]
                lower += 1
                cursor += 1
            elif pivot < items[cursor]:
                upper -= 1
                items[cursor], items[upper] = items[upper], items[cursor]
            else:
                cursor += 1
        if k < lower:
            hi = lower
        elif k >= upper:
            lo = upper
        else:
            return items[k]
