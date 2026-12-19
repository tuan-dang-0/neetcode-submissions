class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l, r = 0, len(nums) - 1

        while l <= r:

            mid = l + (r - l) // 2

            if nums[mid] == target:
                return mid

            # in "right side"
            if nums[mid] <= nums[-1]:

                if target < nums[mid] or target > nums[-1]:
                    r = mid - 1
                else:
                    l = mid + 1
            else:

                if target > nums[-1] and target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
        
        return -1



