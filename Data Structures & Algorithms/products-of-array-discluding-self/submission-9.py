class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lenNums = len(nums)
        fa = [1]*lenNums

        prefix = 1

        for num in range(lenNums):
            fa[num]  = prefix
            prefix *= nums[num]

        suffix = 1
        for nm in range(lenNums-1,-1,-1):
            fa[nm] *=suffix
            suffix *= nums[nm]
        return fa
        