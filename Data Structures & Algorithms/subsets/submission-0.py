class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [] # 放最後答案
        path = [] # 放過程

        def backtrack(start):
            result.append(path.copy())

            for i in range(start, len(nums)):
                # explore
                path.append(nums[i])

                # backtrack
                backtrack(i+1)

                # pop
                path.pop()

        backtrack(0)
        return result