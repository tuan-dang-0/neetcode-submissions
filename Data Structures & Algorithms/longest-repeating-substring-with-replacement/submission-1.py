class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        

        longest = 0

        charCount = defaultdict(int)

        l = 0

        for r in range(len(s)):

            charCount[s[r]] += 1

            currMax = 0

            for c in charCount:
                currMax = max(currMax, charCount[c])

            while (r - l + 1 - currMax) > k:
                charCount[s[l]] -= 1
                l += 1

            longest = max(longest, r - l + 1)
        
        return longest
            
