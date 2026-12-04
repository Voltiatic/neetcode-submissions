class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        l = nums.copy()
        for num in nums:
            l.append(num)
        return l