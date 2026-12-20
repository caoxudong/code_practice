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
        n = len(s)
        is_pal = [[False] * n for _ in range(n)]
        for end in range(n):
            for start in range(end + 1):
                if s[start] == s[end] and (end - start <= 2 or is_pal[start + 1][end - 1]):
                    is_pal[start][end] = True

        dp = [0] * n
        for i in range(n):
            if is_pal[0][i]:
                dp[i] = 0
            else:
                dp[i] = i
                for j in range(i):
                    if is_pal[j + 1][i]:
                        dp[i] = min(dp[i], dp[j] + 1)
        return dp[n - 1]
