class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        path = []


        def backtrack(start):
            result.append(path.copy())

            for i in range(start, len(nums)):

                if i > start and nums[i] == nums[i - 1]:
                    continue

                if len(path) < len(nums):
                    path.append(nums[i])

                    # backtrack
                    backtrack(i+1)

                    # pop
                    path.pop()

        backtrack(0)
        return result