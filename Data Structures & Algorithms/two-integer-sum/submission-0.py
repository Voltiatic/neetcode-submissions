class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dups = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff not in dups:
                dups[num] = i
            else:
                return [dups[diff], i]
        