# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        if not(p) and q or not(q) and p:
            return False
        q1 = deque([p])
        q2 = deque([q])

        while q1 or q2:
            ele1 = q1.popleft()
            ele2 = q2.popleft()

            if not(ele1) and ele2 or ele1 and not(ele2):
                return False
            if not(ele1) and not(ele2):
                continue

            val1 = ele1.val
            val2 = ele2.val

            if val1 != val2:
                return False
            else:
                q1.append(ele1.left)
                q1.append(ele1.right)

                q2.append(ele2.left)
                q2.append(ele2.right)
        if not(q1) and not(q2):
            return True
        else:
            return False