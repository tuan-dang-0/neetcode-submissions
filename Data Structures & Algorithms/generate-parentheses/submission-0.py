class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        curr = []

        ret = []

        def backtrack(i, l, r):

            if i == l == r:
                ret.append("".join(curr))
                return
            
            if l < i:
                curr.append('(')
                backtrack(i, l + 1, r)
                curr.pop()
            
            if r < i and l > r:
                curr.append(')')
                backtrack(i, l, r + 1)
                curr.pop()
        
        backtrack(n, 0, 0)
        return ret