class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        sorted_nums = sorted(nums)
        first_index = {}
        for i, n in enumerate(sorted_nums):
            if n not in first_index:
                first_index[n] = i
        return [first_index[n] for n in nums]
