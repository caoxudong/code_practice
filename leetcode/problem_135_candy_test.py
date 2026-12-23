import unittest
import leetcode.problem_135_candy as problem


class UnitTestData:
    def __init__(self, ratings: list[int], expected: int):
        self.ratings = ratings
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData([1, 0, 2], 5),
    UnitTestData([1, 2, 2], 4),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_135_candy(self):
        for data in unittest_data:
            with self.subTest(data=data):
                solution = problem.Solution()
                result = solution.candy(data.ratings)
                self.assertEqual(result, data.expected)
