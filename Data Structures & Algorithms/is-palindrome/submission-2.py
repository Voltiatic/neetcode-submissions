class Solution:
    def isPalindrome(self, s: str) -> bool:
        min = 0
        max = len(s) - 1
        while min < max:
            sMin = s[min].lower()
            sMax = s[max].lower()
            if not((ord('a') <= ord(sMin) <= ord('z')) or (ord('0') <= ord(sMin) <= ord('9'))):
                min += 1
            elif not((ord('a') <= ord(sMax) <= ord('z')) or (ord('0') <= ord(sMax) <= ord('9'))):
                max -= 1
            else:
                if sMin != sMax:
                    return False
                min += 1
                max -= 1
        return True