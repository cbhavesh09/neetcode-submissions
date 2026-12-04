class Solution:
    def isValid(self, s: str) -> bool:
        dict1 = {'}': '{', ']':'[', ')':'('}
        st = []
        for bracket in s:
            if not st:
                st.append(bracket)
            elif bracket in dict1:
                outBracket = st.pop()
                if outBracket != dict1[bracket]:
                    return False
            else:
                st.append(bracket)
        if not st:
            return True
        return False
        