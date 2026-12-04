class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False
        closeToOpen = {")": "(", "}": "{", "]": "["}
        stack = []
        for l in s:
            if l in closeToOpen:
                if stack and stack[-1] == closeToOpen[l]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(l)
                
        if not stack:
            return True
        else:
            return False
