import unittest
import leetcode.problem_128_longest_consecutive_sequence as problem


class UnitTestData:
    def __init__(self, nums: list[int], expected: int):
        self.nums = nums
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData(nums=[100, 4, 200, 1, 3, 2], expected=4),
    UnitTestData(nums=[0, 3, 7, 2, 5, 8, 4, 6, 0, 1], expected=9),
    UnitTestData(nums=[1, 0, 1, 2], expected=3),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_128_longestConsecutive(self):
        for data in unittest_data:
            with self.subTest(data=data):
                solution = problem.Solution()
                result = solution.longestConsecutive(data.nums)
                self.assertEqual(result, data.expected)
