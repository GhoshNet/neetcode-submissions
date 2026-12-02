class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        sorting = sorted(count.items(), key = lambda x:x[1], reverse = True)
        topK = sorting[:k]
        result = []
        for num, count in topK:
            result.append(num)
        return result