"""
https://leetcode.com/problems/sum-root-to-leaf-numbers/description/


You are given the root of a binary tree containing digits from 0 to 9 only.

Each root-to-leaf path in the tree represents a number.
* For example, the root-to-leaf path 1 -> 2 -> 3 represents the number 123.

Return the total sum of all root-to-leaf numbers. Test cases are generated so that the answer will fit in a 32-bit integer.

A leaf node is a node with no children.


Example 1:
                    1
                   / \
                  2   3
* Input: root = [1,2,3]
* Output: 25
* Explanation:
    * The root-to-leaf path 1->2 represents the number 12.
    * The root-to-leaf path 1->3 represents the number 13.
    * Therefore, sum = 12 + 13 = 25.

Example 2:
                    4
                   / \
                  9   0
                 / \
                5   1
* Input: root = [4,9,0,5,1]
* Output: 1026
* Explanation:
    * The root-to-leaf path 4->9->5 represents the number 495.
    * The root-to-leaf path 4->9->1 represents the number 491.
    * The root-to-leaf path 4->0 represents the number 40.
    * Therefore, sum = 495 + 491 + 40 = 1026.

Constraints:
* The number of nodes in the tree is in the range [1, 1000].
* 0 <= Node.val <= 9
* The depth of the tree will not exceed 10.
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from common_data_structure.binary_tree_node import TreeNode


class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        retval = 0
        stack: list[tuple[TreeNode, int]] = [(root, root.val)] if root else []
        while len(stack) > 0:
            node, num = stack.pop()
            if node.left is None and node.right is None:
                retval += num
            if node.right is not None:
                stack.append((node.right, num * 10 + node.right.val))
            if node.left is not None:
                stack.append((node.left, num * 10 + node.left.val))
        return retval
