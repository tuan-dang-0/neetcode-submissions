class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        def doOp(n1, n2, op):

            if op == '+':
                return n1 + n2
            
            if op == '-':
                return n1 - n2
            
            if op == '*':
                return n1 * n2
            
            if op == '/':
                return int(float(n1 / n2))
            
        
        ops = set(['+', '-', '*', '/'])

        stk = []

        for token in tokens:

            if token in ops:

                n2, n1 = stk.pop(), stk.pop()

                res = doOp(n1, n2, token)

                stk.append(res)
            
            else:
                stk.append(int(token))
        
        return stk[0]
            
        


