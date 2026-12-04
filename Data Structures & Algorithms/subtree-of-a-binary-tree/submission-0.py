# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSameTree(p, q):
            if not p and not q: return True
            if not p or not q: return False

            q1 = deque([p])
            q2 = deque([q])

            while q1 and q2:
                ele1 = q1.popleft()
                ele2 = q2.popleft()

                if not ele1 and not ele2:
                    continue
                
                if not ele1 or not ele2 or ele1.val != ele2.val:
                    return False

                q1.append(ele1.left)
                q1.append(ele1.right)
                q2.append(ele2.left)
                q2.append(ele2.right)

            return True
        
        if not subRoot:
            return True
        if not root:
            return False
        
        if isSameTree(root, subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        