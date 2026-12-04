# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        q1 = deque([p])
        q2 = deque([q])
        while q1 and q2:
            element1 = q1.popleft()
            element2 = q2.popleft()

            if (element1 is None and element2 is None):
                continue

            if (element1 is not None and element2 is None) or (element1 is None and element2 is not None):
                return False
                
            val1 = element1.val
            val2 = element2.val
            
            if val1 != val2:
                return False
            else:
                q1.append(element1.left)
                q1.append(element1.right)

                q2.append(element2.left)
                q2.append(element2.right)
        return True


