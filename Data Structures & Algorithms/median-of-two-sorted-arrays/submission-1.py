class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        ## Median has equal number of elements on left and right

        # Where all elements in left partition is less than elements 
        # in right partition
        
        totalLen = len(nums1) + len(nums2)

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        l, r = 0, len(nums1) - 1

        while True:

            ind1 = (l + r) // 2

            L1 = nums1[ind1] if 0 <= ind1 < len(nums1) else float("-inf")
            R1 = nums1[ind1 + 1] if ind1 + 1 < len(nums1) else float("inf")

            ind2 = totalLen // 2 - (ind1 + 1) - 1
            L2 = nums2[ind2] if 0 <= ind2 < len(nums2) else float("-inf")
            R2 = nums2[ind2 + 1] if 0 <= ind2 + 1 < len(nums2) else float("inf")

            if R2 >= L1 and R1 >= L2:
                if totalLen % 2 == 0:
                    return (max(L1, L2) + min(R1, R2)) / 2
                else:
                    return min(R1, R2)
            
            elif R2 < L1:
                r = ind1 - 1
            else:
                l = ind1 + 1



