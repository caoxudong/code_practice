"""
https://leetcode.com/problems/palindrome-partitioning-ii/description/


Given a string s, partition s such that every substring of the partition is a palindrome.

Return the minimum cuts needed for a palindrome partitioning of s.


Example 1:
* Input: s = "aab"
* Output: 1
* Explanation: The palindrome partitioning ["aa","b"] could be produced using 1 cut.

Example 2:
* Input: s = "a"
* Output: 0

Example 3:
* Input: s = "ab"
* Output: 1

Constraints:
* 1 <= s.length <= 2000
* s consists of lowercase English letters only.
"""


class Solution:
    def minCut(self, s: str) -> int:
        def is_palindrome(sub):
            return sub == sub[::-1]

        def backtrack(start, path):
            if start == len(s):
                result.append(path[:])
                return
            for end in range(start + 1, len(s) + 1):
                if is_palindrome(s[start:end]):
                    backtrack(end, path + [s[start:end]])

        result = []
        backtrack(0, [])

        min_cut = float("inf")
        for partition in result:
            min_cut = min(min_cut, len(partition) - 1)
        return min_cut
