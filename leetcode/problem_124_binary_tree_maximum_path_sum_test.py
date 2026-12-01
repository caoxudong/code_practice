import unittest
from common_data_structure.binary_tree_node import TreeNode
import leetcode.problem_124_binary_tree_maximum_path_sum as problem


class UnitTestData:
    def __init__(self, root: TreeNode | None, expected: int):
        self.root = root
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData(
        root=TreeNode(1, TreeNode(2), TreeNode(3)),
        expected=6,
    ),
    UnitTestData(
        root=TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7))),
        expected=42,
    ),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_124_maxPathSum(self):
        for data in unittest_data:
            self.assertEqual(problem.Solution().maxPathSum(data.root), data.expected)
