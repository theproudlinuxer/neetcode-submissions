class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0]*(n+1) # so as to get 0 to n
        
        # initial conditions: 
        dp[0] = 1   # 1 way to climb 0 steps
        dp[1] = 1   # 1 way to climb 1 step

        for i in range(2, n+1):
            dp[i] = dp[i-1] + dp[i-2]

        return dp[n]
