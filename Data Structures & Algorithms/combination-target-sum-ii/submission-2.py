class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []
        total = 0
        def backtrack(index, total, subset):
            if total == target :
                return result.append(subset.copy())
            if index >= len(candidates):
                return
            if total > target :
                return
                
            subset.append(candidates[index])
            sum = total + candidates[index]
            backtrack(index+1, sum, subset)
            e= subset.pop()
            sum = sum -e 
            next_index = index + 1
            while (next_index < len(candidates) and
                   candidates[next_index] == candidates[index]):
                next_index += 1
            backtrack(next_index, sum, subset)
        backtrack(0,0,[])
        return result