import unittest
import leetcode.problem_129_sum_root_to_leaf_numbers as problem


class UnitTestData:
    def __init__(self, root: problem.TreeNode | None, expected: int):
        self.root = root
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData(root=problem.TreeNode(1, problem.TreeNode(2), problem.TreeNode(3)), expected=25),
    UnitTestData(
        root=problem.TreeNode(4, problem.TreeNode(9, problem.TreeNode(5), problem.TreeNode(1)), problem.TreeNode(0)),
        expected=1026,
    ),
    UnitTestData(
        root=problem.TreeNode(
            1,
            problem.TreeNode(2, problem.TreeNode(3), problem.TreeNode(4)),
            problem.TreeNode(5, problem.TreeNode(6), problem.TreeNode(7)),
        ),
        expected=522,
    ),
    UnitTestData(root=problem.TreeNode(0, problem.TreeNode(1), problem.TreeNode(2)), expected=3),
    UnitTestData(root=problem.TreeNode(1, problem.TreeNode(0), problem.TreeNode(0)), expected=10),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_129_sumNumbers(self):
        solution = problem.Solution()
        for data in unittest_data:
            self.assertEqual(solution.sumNumbers(data.root), data.expected)
