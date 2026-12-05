class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        maxI = 0
        for num in nums:
            count[num] = 1 + count.get(num, 0)
            maxI = max(maxI, count[num])
        freq = [[] for i in range(maxI + 1)]
        for num, cnt in count.items():
            freq[cnt].append(num)
        res = []
        for i in range(maxI, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res