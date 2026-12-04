class Solution:
    def check(self, nums: List[int]) -> bool:
        wrong = 0
        for i in range(len(nums)):
            if nums[i] < nums[i - 1]:
                wrong += 1
        
        return wrong <= 1