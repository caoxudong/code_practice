import unittest
import leetcode.problem_132_palindrome_partitioning_ii as problem


class UnitTestData:
    def __init__(self, s: str, expected: int):
        self.s = s
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData("aab", 1),
    UnitTestData("a", 0),
    UnitTestData("ab", 1),
    UnitTestData("ababababababababababababcbabababababababababababa", 0),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_132_min_cut(self):
        solution = problem.Solution()
        for data in unittest_data:
            with self.subTest(s=data.s):
                self.assertEqual(solution.minCut(data.s), data.expected)
