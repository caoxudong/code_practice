import unittest
import leetcode.problem_131_palindrome_partitioning as problem


class UnitTestData:
    def __init__(self, s: str, expected: list[list[str]]):
        self.s = s
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData("aab", [["a", "a", "b"], ["aa", "b"]]),
    UnitTestData("a", [["a"]]),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_131_partition(self):
        solution = problem.Solution()
        for data in unittest_data:
            with self.subTest(s=data.s):
                self.assertEqual(solution.partition(data.s), data.expected)
