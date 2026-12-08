class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result=[]
        total=0
        def backtrack(index, total, subset):
            if total == target :
                return result.append(subset.copy())
            if index >= len(nums):
                return 
            if total > target :
                return

            subset.append(nums[index]) 
            sum = total+nums[index]
            #pick(we can pick one index multiple times so no need to move forward)
            backtrack(index, sum, subset)
            #not pick
            e = subset.pop()
            sum = sum - e
            backtrack(index+1,sum , subset)
        backtrack(0, 0, [])
        return result