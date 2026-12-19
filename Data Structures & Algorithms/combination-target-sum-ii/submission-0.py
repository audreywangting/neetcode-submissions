class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        path = []
        candidates.sort()
        
        def backtrack(start, target):
            if sum(path) == target:
                result.append(path.copy())
                return 

            if sum(path) > target:
                return 

            for i in range(start, len(candidates)):

                if i> start and candidates[i] == candidates[i-1]:
                    continue

                # explore
                path.append(candidates[i])

                # backtrack
                backtrack(i+1, target)

                # pop
                path.pop()


        backtrack(0, target)
        return result
