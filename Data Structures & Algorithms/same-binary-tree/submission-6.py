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
            eleP = q1.popleft()
            eleQ = q2.popleft()

            if eleP is None and eleQ is None:
                continue
            elif eleP is None or eleQ is None:
                return False
            else:
                if eleP.val == eleQ.val:
                    q1.append(eleP.left)
                    q1.append(eleP.right)
                    q2.append(eleQ.left)
                    q2.append(eleQ.right)
                else:
                    return False
        return True