class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0] * (n+1) # 因為要包含dp[0] = 0, 所以 +1

        # base case
        dp[0] = 1
        dp[1] = 1

        for i in range(2, n+1): # 從2開始因為已經把base case設定好了，
            dp[i] = dp[i-1] + dp[i-2]


        return dp[n]