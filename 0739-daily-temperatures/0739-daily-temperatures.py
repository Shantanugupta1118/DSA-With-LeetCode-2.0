class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        st = []
        n = len(temperatures)
        res = [0]*n
        
        for i in reversed(range(n)):
            while (len(st) > 0) and (temperatures[st[-1]] <= temperatures[i]):
                st.pop()
            if st:
                res[i] = st[-1] - i 
            st.append(i)
        return res