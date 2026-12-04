class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                temp_s, index_s = stack.pop(-1)
                res[index_s] = i - index_s
            stack.append([temp, i])
        return res
        