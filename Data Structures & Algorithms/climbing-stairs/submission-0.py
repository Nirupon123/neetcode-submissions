class Solution:
    def climbStairs(self, n: int) -> int:
      prev = 1
      prev2 = 1

      for index in range(2,n+1):
        curr = prev+prev2
        prev2 = prev
        prev = curr
      return prev  

      
