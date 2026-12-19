class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        path = []

        def backtrack(start, target):
            if sum(path) == target:
                result.append(path.copy())
                return
            
            if sum(path) > target:
                return 

            for i in range(start, len(nums)):
                # explore
                path.append(nums[i])

                # backtrack
                backtrack(i, target) # not i+1 因為同一個數字可以重複利用

                # pop
                path.pop()

        backtrack(0, target)

        return result