import unittest
import leetcode.problem_133_clone_graph as problem
import common_data_structure.graph as graph


class UnitTestData:
    def __init__(self, adj_list: list[list[int]], expected: list[list[int]]):
        self.adj_list = adj_list
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData(adj_list=[[2, 4], [1, 3], [2, 4], [1, 3]], expected=[[2, 4], [1, 3], [2, 4], [1, 3]]),
    UnitTestData(adj_list=[[]], expected=[[]]),
    UnitTestData(adj_list=[], expected=[]),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_133_cloneGraph(self):
        for data in unittest_data:
            with self.subTest(data=data):
                node = graph.Node.from_adj_list(data.adj_list)
                result = problem.Solution().cloneGraph(node)
                expected = graph.Node.from_adj_list(data.expected)
                graph.assertGraphNodeEqual(result, expected)
