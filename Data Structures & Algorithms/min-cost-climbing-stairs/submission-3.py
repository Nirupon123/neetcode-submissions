class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1] * n
        def rec(index, dp):
            
            if index == 0 :
                return cost[0]
            if index == 1 :
                return cost[1]
            if dp[index] != -1:
                return dp[index]
            dp[index] = cost[index] + min(rec(index-1, dp), rec(index-2, dp))
            return dp[index]
        return min(rec(n-1,dp), rec(n-2,dp))
            
            
            
