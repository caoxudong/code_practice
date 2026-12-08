import unittest
import leetcode.problem_126_word_ladder_ii as problem


class UnitTestData:
    def __init__(self, beginWord: str, endWord: str, wordList: list[str], expected: list[list[str]]):
        self.beginWord = beginWord
        self.endWord = endWord
        self.wordList = wordList
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData(
        beginWord="hit",
        endWord="cog",
        wordList=["hot", "dot", "dog", "lot", "log", "cog"],
        expected=[["hit", "hot", "dot", "dog", "cog"], ["hit", "hot", "lot", "log", "cog"]],
    ),
    UnitTestData(beginWord="hit", endWord="cog", wordList=["hot", "dot", "dog", "lot", "log"], expected=[]),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_126_findLadders(self):
        for data in unittest_data:
            with self.subTest(data=data):
                solution = problem.Solution()
                result = solution.findLadders(data.beginWord, data.endWord, data.wordList)
                result_sorted = sorted([sorted(path) for path in result])
                expected_sorted = sorted([sorted(path) for path in data.expected])
                self.assertEqual(result_sorted, expected_sorted)
