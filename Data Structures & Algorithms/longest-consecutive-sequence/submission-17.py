class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        numSet = set(nums)
        counter =0
        for num in numSet:
            lcounter= 1
            if num-1 not in numSet:
                while num+lcounter in numSet:
                    lcounter+=1
                counter = max(lcounter,counter)
        return counter

        