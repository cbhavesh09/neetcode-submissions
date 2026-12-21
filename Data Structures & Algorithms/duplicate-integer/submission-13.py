class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hset = set(nums)
        return not len(hset)==len(nums)
        