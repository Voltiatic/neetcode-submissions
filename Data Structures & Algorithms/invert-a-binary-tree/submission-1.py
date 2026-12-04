# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        q = deque([root])
        while q:
            element = q.popleft()
            
            element.left, element.right = element.right, element.left

            if element.left:
                q.append(element.left)
            if element.right:
                q.append(element.right)

        return root
