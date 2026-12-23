class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for word in strs:
            encodedString= encodedString+ str(len(word))+'#'+ word
        return encodedString

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        l = 0
        decodedList= []
        while l <len(s):
            lenWord = ''
            while s[l]!='#':
                lenWord+=s[l]
                l+=1
            l+=1
            decodedList.append(s[l:l+int(lenWord)])
            l = l+int(lenWord)
        return decodedList



