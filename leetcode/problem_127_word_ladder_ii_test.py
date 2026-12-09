import unittest
import leetcode.problem_127_word_ladder_ii as problem


class UnitTestData:
    def __init__(self, beginWord: str, endWord: str, wordList: list[str], expected: int):
        self.beginWord = beginWord
        self.endWord = endWord
        self.wordList = wordList
        self.expected = expected


unittest_data: list[UnitTestData] = [
    UnitTestData(
        beginWord="hit",
        endWord="cog",
        wordList=["hot", "dot", "dog", "lot", "log", "cog"],
        expected=5,
    ),
    UnitTestData(beginWord="hit", endWord="cog", wordList=["hot", "dot", "dog", "lot", "log"], expected=0),
]


class TestSolution(unittest.TestCase):
    def test_leetcode_127_ladderLength(self):
        for data in unittest_data:
            with self.subTest(data=data):
                solution = problem.Solution()
                result = solution.ladderLength(data.beginWord, data.endWord, data.wordList)
                self.assertEqual(result, data.expected)
