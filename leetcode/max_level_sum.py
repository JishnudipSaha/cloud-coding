# Definition for a binary tree node.
import collections
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        # solving this with BFS
        max_sum = float("-inf")
        q = collections.deque([root])
        resultLevel = 0
        currentLevel = 1
        while q:
            n = len(q)
            s = 0
            for _ in range(n):
                node = q.popleft()
                s += node.val
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if s > max_sum:
                max_sum = s
                resultLevel = currentLevel
            currentLevel += 1
        return resultLevel
            