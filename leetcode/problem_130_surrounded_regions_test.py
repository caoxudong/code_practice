import unittest
import leetcode.problem_130_surrounded_regions as problem


class UnitTestData:
    def __init__(self, board: list[list[str]], expected: list[list[str]]):
        self.board = board
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData(
        board=[["X", "X", "X", "X"], ["X", "O", "O", "X"], ["X", "X", "O", "X"], ["X", "O", "X", "X"]],
        expected=[["X", "X", "X", "X"], ["X", "X", "X", "X"], ["X", "X", "X", "X"], ["X", "O", "X", "X"]],
    ),
    UnitTestData(
        board=[["X"]],
        expected=[["X"]],
    ),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_130_solve(self):
        for data in unittest_data:
            with self.subTest(data=data):
                problem.Solution().solve(data.board)
                self.assertEqual(data.board, data.expected)
