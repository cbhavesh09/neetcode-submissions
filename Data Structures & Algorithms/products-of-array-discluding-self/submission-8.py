class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1
        postfix = 1
        nm = [1]*(len(nums)+1)
        nm2 = [1]*(len(nums))
        for num in range(1,len(nums)+1):
            nm[num]= nums[num-1]*prefix
            prefix = nm[num]

        for n in range(len(nums)-1,-1,-1):
            nm2[n]= nums[n]*postfix
            postfix = nm2[n]

        for x in range(1,len(nums)):
            nm[x-1]= nm2[x]*nm[x-1]

        return nm[:len(nums)]

        
            
        