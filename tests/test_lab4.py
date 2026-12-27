import math
import unittest

from lab4 import Stack, gcd_iter, gcd_rec, insertion_sort, merge_sort, quickselect
from lab4.datasets import KINDS, dataset


class LabTests(unittest.TestCase):
    def test_sorts(self):
        """Проверяет порядок элементов и сохранность исходного списка"""
        for fn in (insertion_sort, merge_sort):
            for values in ([], [4], [-5, 0, 6], [8, 4, 2], [4, -2, -2, 0]):
                with self.subTest(fn=fn.__name__, values=values):
                    before = values.copy()
                    result = fn(values)
                    self.assertEqual(result, sorted(before))
                    self.assertEqual(values, before)
                    self.assertIsNot(values, result)

    def test_stability(self):
        """Проверяет, что элементы с равными ключами сохраняют исходный порядок"""
        values = [(2, "c"), (1, "b"), (2, "a"), (1, "d")]
        for fn in (insertion_sort, merge_sort):
            self.assertEqual(fn(values, key=lambda x: x[0]),
                             [values[1], values[3], values[0], values[2]])

    def test_invalid_sort(self):
        """Проверяет обработку неверного типа входа и несравнимых элементов"""
        for fn in (insertion_sort, merge_sort):
            for values in (10, [2, "a"]):
                with self.assertRaises(TypeError):
                    fn(values)

    def test_gcd(self):
        """Проверяет обе реализации НОД и обработку неверных аргументов"""
        for fn in (gcd_rec, gcd_iter):
            for a, b in ((0, 0), (0, -26), (-36, 24), (35, 18)):
                self.assertEqual(fn(a, b), math.gcd(a, b))
            for bad in (True, 1.5, "4"):
                with self.assertRaises(TypeError):
                    fn(7, bad)

    def test_generators(self):
        """Проверяет размер, содержимое и воспроизводимость тестовых наборов"""
        for kind in KINDS:
            for n in (0, 1, 150):
                values = dataset(kind, n, seed=47)
                self.assertEqual(values, dataset(kind, n, seed=47))
                self.assertEqual(len(values), n)
        self.assertEqual(dataset("sorted", 5), list(range(5)))
        self.assertEqual(dataset("reverse", 5), list(range(4, -1, -1)))
        nearly = dataset("nearly", 100, 31)
        self.assertEqual(sorted(nearly), list(range(100)))
        self.assertEqual(sum(i != v for i, v in enumerate(nearly)), 2)
        self.assertLessEqual(len(set(dataset("duplicates", 80, 31))), 5)

    def test_stack(self):
        """Проверяет порядок извлечения элементов и операции с пустым стеком"""
        stack = Stack()
        self.assertFalse(stack)
        for method in (stack.pop, stack.peek):
            with self.assertRaises(IndexError):
                method()
        stack.push("a")
        stack.push("b")
        self.assertTrue(stack)
        self.assertEqual(stack.peek(), "b")
        self.assertEqual(len(stack), 2)
        self.assertEqual([stack.pop(), stack.pop()], ["b", "a"])
        self.assertFalse(stack)

    def test_selection(self):
        """Сверяет выбор по индексу с сортировкой и проверяет границы индекса"""
        for kind in KINDS:
            values = dataset(kind, 25, 99)
            before = values.copy()
            self.assertEqual([quickselect(values, k) for k in range(25)], sorted(values))
            self.assertEqual(values, before)
        for values, k in (([], 0), ([1], -1), ([1], 1)):
            with self.assertRaises(IndexError):
                quickselect(values, k)
