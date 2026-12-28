# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def preorderTraversal(self, root):
        preorder=[]
        def dfs(root):
            if root:
                preorder.append(root.val)
                dfs(root.left)
                dfs(root.right)
        dfs(root)
        return preorder
        