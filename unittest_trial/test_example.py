import unittest


def division_func(a, b):
    """Функция деления одного числа на другое."""
    return a / b


class TestExample(unittest.TestCase):

    @unittest.expectedFailure
    def test_fail(self):
        self.assertTrue(False, 'Ожидаем истинное значение')

    def test_zero_division(self):
        with self.assertRaises(
            ZeroDivisionError,
            msg='Ожидалась ошибка деления на ноль'
        ):
            division_func(1, 0)
