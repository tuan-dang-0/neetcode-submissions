class Solution:
    def findMin(self, nums: List[int]) -> int:
        

        l, r = 0, len(nums) - 1

        ret = nums[0]

        while l <= r:

            mid = l + (r - l) // 2

            # go left

            if nums[mid] <= nums[-1]:
                ret = min(ret, nums[mid])
                r = mid - 1
            else:
                l = mid + 1
        
        return ret


            # go right