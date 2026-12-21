import unittest
import leetcode.problem_134_gas_station as problem


class UnitTestData:
    def __init__(self, gas: list[int], cost: list[int], expected: int):
        self.gas = gas
        self.cost = cost
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData(gas=[1, 2, 3, 4, 5], cost=[3, 4, 5, 1, 2], expected=3),
    UnitTestData(gas=[2, 3, 4], cost=[3, 4, 3], expected=-1),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_134_canCompleteCircuit(self):
        for data in unittest_data:
            with self.subTest(data=data):
                result = problem.Solution().canCompleteCircuit(data.gas, data.cost)
                self.assertEqual(result, data.expected)
