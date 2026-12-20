class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def backtrack():
            if len(path) == len(nums):
                result.append(path.copy())
                return 

            for i in range(len(nums)):
                # explore
                if nums[i] not in path:
                    path.append(nums[i])

                    # backtrack
                    backtrack()

                    # pop
                    path.pop()

        backtrack()
        return result