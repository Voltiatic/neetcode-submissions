class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        val = nums[0]
        count = 1

        for i in range(1, len(nums)):
            if nums[i] == val:
                count += 1
            else:
                if count == 0:
                    count = 1
                    val = nums[i]
                else:
                    count -= 1
            if count > len(nums) // 2:
                return val
        return val