class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hset = {}
        for i,num in enumerate(nums):
            diff = target - num
            if diff in hset:
                return [hset[diff],i]
            hset[num]=i
        
           
        