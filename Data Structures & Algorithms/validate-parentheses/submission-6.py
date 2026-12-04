class Solution:
    def isValid(self, s: str) -> bool:
        dict1 = {'}': '{', ']':'[', ')':'('}
        st = []
        for bracket in s:
            if bracket in dict1:
                outBracket = st.pop() if st else '#'
                if outBracket != dict1[bracket]:
                    return False
            else:
                st.append(bracket)
        return not st
        