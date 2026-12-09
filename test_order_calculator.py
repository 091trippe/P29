"""Модульні тести для класу OrderCalculator.

Запуск: python test_order_calculator.py
"""

import sys
import unittest

from order_calculator import OrderCalculator


class TestOrderCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = OrderCalculator()

    def test_1_regular_order(self):
        """calculate_total(150, 2) → 300"""
        self.assertEqual(self.calculator.calculate_total(150, 2), 300)

    def test_2_quantity_one(self):
        """calculate_total(150, 1) → 150"""
        self.assertEqual(self.calculator.calculate_total(150, 1), 150)

    def test_3_quantity_zero(self):
        """calculate_total(150, 0) → 0"""
        self.assertEqual(self.calculator.calculate_total(150, 0), 0)

    def test_4_negative_price(self):
        """calculate_total(-10, 2) → помилка вхідних даних"""
        with self.assertRaises(ValueError):
            self.calculator.calculate_total(-10, 2)

    def test_5_negative_quantity(self):
        """calculate_total(150, -1) → помилка вхідних даних"""
        with self.assertRaises(ValueError):
            self.calculator.calculate_total(150, -1)


class NumberedResult(unittest.TextTestResult):
    """Виводить кожен тест рядком «Тест N: опис — PASS/FAIL»."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.number = 0

    def _report(self, test, status):
        self.number += 1
        description = test.shortDescription() or str(test)
        self.stream.writeln(f"Тест {self.number}: {description} — {status}")

    def addSuccess(self, test):
        unittest.TestResult.addSuccess(self, test)
        self._report(test, "PASS")

    def addFailure(self, test, err):
        unittest.TestResult.addFailure(self, test, err)
        self._report(test, "FAIL")

    def addError(self, test, err):
        unittest.TestResult.addError(self, test, err)
        self._report(test, "ERROR")


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestOrderCalculator)
    runner = unittest.TextTestRunner(resultclass=NumberedResult, verbosity=0,
                                     stream=sys.stdout)
    result = runner.run(suite)

    failed = len(result.failures) + len(result.errors)
    passed = result.testsRun - failed
    print(f"Підсумок: {passed} тестів пройдено, {failed} помилок.")
    sys.exit(0 if result.wasSuccessful() else 1)
