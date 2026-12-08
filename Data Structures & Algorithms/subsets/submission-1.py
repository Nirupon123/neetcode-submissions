class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        def backtrack(index, subset):
            if index >= len(nums):
                return result.append(subset.copy()) 
            subset.append(nums[index])
            #pick
            backtrack(index + 1, subset)
            #not pick
            subset.pop()
            backtrack(index + 1, subset)
        backtrack(0, [])
        return result
