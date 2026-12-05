class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        q = deque([])

        ret = []

        for i, num in enumerate(nums):

            while q and q[-1][1] < num:
                q.pop()

            q.append((i, num))

            if q and q[0][0] == i - k:
                q.popleft()
            
            if i + 1 >= k:
                ret.append(q[0][1])
        
        return ret
            

            

