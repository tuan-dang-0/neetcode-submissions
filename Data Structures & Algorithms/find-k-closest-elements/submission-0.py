class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        def closer(a, b, x):

            return abs(a - x) < abs(b - x) or abs(a - x) == abs(b - x) and a < b

        l, r = 0, len(arr) - 1

        while r - l + 1 > k:

            if closer(arr[l], arr[r], x):
                r -= 1
            else:
                l += 1
        
        return arr[l : r + 1]

