class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zerocnt = 1, 0
        for num in nums:
            if num == 0:
                zerocnt += 1
            else:
                prod *= num
        if zerocnt > 1:
            return [0] * len(nums)
        
        res = [0] * len(nums)
        for i, v in enumerate(nums):
            if zerocnt == 1:
                if v != 0:
                    res[i] = 0
                else:
                    res[i] = prod
            else:
                res[i] = prod // v
        return res