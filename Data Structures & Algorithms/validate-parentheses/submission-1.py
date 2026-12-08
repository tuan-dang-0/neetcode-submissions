class Solution:
    def isValid(self, s: str) -> bool:
        closedToOpen = {')' : '(', '}' : '{', ']' : '['}


        stk = []

        for c in s:

            if c in closedToOpen:
                if not stk or stk[-1] != closedToOpen[c]:
                    return False
                stk.pop()
            else:
                stk.append(c)
        
        return len(stk) == 0