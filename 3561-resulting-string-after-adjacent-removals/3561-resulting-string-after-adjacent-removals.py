class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for c in s:
            if st:
                d = abs(ord(c) - ord(st[-1]))
                if d == 1 or d == 25:
                    st.pop()
                    continue
            st.append(c)
        return "".join(st)