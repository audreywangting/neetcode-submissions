class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        nums = [] # 放還沒找到更熱天氣的index
        result = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while nums and temperatures[i] > temperatures[nums[-1]]:
                prev = nums.pop()
                result[prev] = i - prev

            nums.append(i)

        return result
