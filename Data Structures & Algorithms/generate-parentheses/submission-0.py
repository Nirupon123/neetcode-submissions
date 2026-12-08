class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        bracket = [""] * (n * 2)

        def backtrack(index, bracket, total):
            if index >= len(bracket):
                if total == 0:
                    result.append("".join(bracket))
                return
            elif total > len(bracket)//2:
                return
            elif total < 0:
                return

            #pick "("
            bracket[index] = "("
            Sum = total + 1
            backtrack(index + 1, bracket, Sum)

            #pick ")"
            bracket[index] = ")"
            Sum = total - 1
            backtrack(index + 1, bracket, Sum)

        backtrack(0, bracket, 0)
        return result