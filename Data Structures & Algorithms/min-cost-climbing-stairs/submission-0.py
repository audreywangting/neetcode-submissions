class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)    
        dp = [0] * (n+1)
        # dp[i] = 到達第 i 階時，已經花費的最少金額

        # base case
        dp[0] = 0
        dp[1] = 0

        for i in range(2, n+1):
            # 走一步
            one_step = dp[i-1] + cost[i-1]
            
            # 走兩步
            two_step = dp[i-2] + cost[i-2]
            dp[i] = min(one_step, two_step)


        return dp[n]