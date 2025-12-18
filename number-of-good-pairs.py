class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        freq = {}
        pairs = 0
        for n in nums:
            pairs += freq.get(n, 0)
            freq[n] = freq.get(n, 0) + 1
        return pairs
