class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        

        stk = []

        output = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):

            while stk and stk[-1][1] < temp:

                prevInd, prevTemp = stk.pop()

                output[prevInd] = i - prevInd
            
            stk.append((i, temp))
        
        return output

