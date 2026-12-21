class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hset = {}
        if(len(s)!=len(t)):
            return False
        for word in s:
            hset[word] = 1+ hset.get(word,0)
        
        for char in t:
            if char not in hset:
                return False
            hset[char]-=1
            if hset[char]<0:
                return False
        return True
        
        
        