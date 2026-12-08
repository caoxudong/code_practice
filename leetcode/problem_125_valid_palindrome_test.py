import unittest
import leetcode.problem_125_valid_palindrome as problem


class UnitTestData:
    def __init__(self, s: str, expected: bool):
        self.s = s
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData(s="A man, a plan, a canal: Panama", expected=True),
    UnitTestData(s="race a car", expected=False),
    UnitTestData(s=" ", expected=True),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_125_isPalindrome(self):
        for data in unittest_data:
            with self.subTest(s=data.s):
                solution = problem.Solution()
                result = solution.isPalindrome(data.s)
                self.assertEqual(result, data.expected)
