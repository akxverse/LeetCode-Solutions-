# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def postorderTraversal(self, root):
        postorder=[]
        def traverse(root):
            if root:
                traverse(root.left)
                traverse(root.right)
                postorder.append(root.val)
        traverse(root)
        return postorder
        