class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        num_set = set(nums)
        res = 1
        while res in num_set:
            res += 1
        return res
