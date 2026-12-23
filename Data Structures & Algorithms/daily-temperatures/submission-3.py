class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = []
        res = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while s and temperatures[s[-1]] < temp:
                lastIdx = s.pop()
                res[lastIdx] = i - lastIdx
            
            s.append(i)

        return res