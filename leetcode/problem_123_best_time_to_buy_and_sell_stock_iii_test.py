import unittest
import leetcode.problem_123_best_time_to_buy_and_sell_stock_iii as problem


class UnitTestData:
    def __init__(self, prices: list[int] = [], expected: int = 0):
        self.prices = prices
        self.expected = expected


unittest_data = [
    # UnitTestData(prices=[3, 3, 5, 0, 0, 3, 1, 4], expected=6),
    # UnitTestData(prices=[1, 2, 3, 4, 5], expected=4),
    # UnitTestData(prices=[7, 6, 4, 3, 1], expected=0),
    UnitTestData(prices=[1, 2, 4, 2, 5, 7, 2, 4, 9, 0], expected=13),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_123_maxProfit(self):
        s = problem.Solution()
        for item in unittest_data:
            result = s.maxProfit(item.prices)
            self.assertEqual(result, item.expected)
