class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums or k == 0:
            return []
        buckets = [[] for _ in range(len(nums)+1)]
        hset = {}
        fa = []
        for num in nums:
            hset[num]= 1+ hset.get(num,0)          
        for n in hset:
            buckets[hset[n]].append(n)
        for nmbr in range(len(buckets)-1,-1,-1):
            if not buckets[nmbr]:
                continue
            if len(fa)==k:
                return fa
            for nm in buckets[nmbr]:
                if len(fa)==k:
                    return fa
                fa.append(nm)
        return fa
        


        