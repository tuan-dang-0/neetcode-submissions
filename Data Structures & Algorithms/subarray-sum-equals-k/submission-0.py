class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        

        prefix = defaultdict(int)

        prefix[0] += 1

        currSum = 0

        ret = 0

        for num in nums:

            currSum += num

            complement = currSum - k

            ret += prefix[complement]

            prefix[currSum] += 1
        
        return ret