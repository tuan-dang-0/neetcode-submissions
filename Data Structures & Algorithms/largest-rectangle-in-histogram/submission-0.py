class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        

        stk = []

        maxHeight = 0

        heights.append(0)

        for i, height in enumerate(heights):

            minI = i

            while stk and stk[-1][1] > height:

                prevInd, prevHeight = stk[-1]

                maxHeight = max(maxHeight, prevHeight * (i - prevInd))

                stk.pop()

                minI = prevInd
            
            stk.append((minI, height))
        
        return maxHeight
                