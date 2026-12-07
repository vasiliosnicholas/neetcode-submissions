# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def getHeight(self, node: Optional[TreeNode]) -> int:
        if not node:
            return 0
        if node in self.memo:
            return self.memo[node]
        self.memo[node] = max(self.getHeight(node.left), self.getHeight(node.right)) + 1
        return self.memo[node]

    def _isBalanced(self, root: Optional[TreeNode]) -> bool:
        return not root or abs(self.getHeight(root.left)  - self.getHeight(root.right) ) <= 1 and self._isBalanced(root.left) and self._isBalanced(root.right)
    
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.memo = dict[TreeNode, int]()
        return self._isBalanced(root)