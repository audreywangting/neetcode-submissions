class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # put temperatures index into stack
        # compare temperature w/ stack[-1]
        # put index in nums into result 

        nums = [] # stack to keep larger num
        result = [0] * len(temperatures)
        for i in range(len(temperatures)):
            while nums and temperatures[i] > temperatures[nums[-1]]:
                prev = nums.pop()
                result[prev] = i - prev

            nums.append(i)

        return result

        # case 1:
        # 30, 38 >> result = 1
        # case 2:
        # 38, 20, 36, 35, 40 >> result = 4
