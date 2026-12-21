class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hset = defaultdict(list)
        for word in strs:
            list1 = [0]*26
            for char in word:
                list1[ord(char)-ord('a')]+=1
            hset[tuple(list1)].append(word)
        return list(hset.values())