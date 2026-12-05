class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if len(t) > len(s): return ""

        countsT = {}
        countsS = {}

        matches = 0

        ret = [-1, -1]


        # Want counts for all letters in T to match in S

        # Sliding window, when we shrink the window, check if too few count for a given letter (reduce matches)

        # When growing window, check if we have enough of a count for a letter for a match

        # First get counts for t

        for c in t:
            countsT[c] = 1 + countsT.get(c, 0)
        
        l = 0
        for r in range(len(s)):
            countsS[s[r]] = 1 + countsS.get(s[r], 0)

            if s[r] in countsT and countsS[s[r]] == countsT[s[r]]:
                matches += 1
            
            while matches == len(countsT):

                if ret[0] == -1 or (r - l + 1) < (ret[1] - ret[0] + 1):

                    ret[0], ret[1] = l, r

                countsS[s[l]] -= 1

                if s[l] in countsT and countsS[s[l]] == countsT[s[l]] - 1:
                    matches -= 1
                
                l += 1
        
        return "" if ret[0] == -1 else s[ret[0] : ret[1] + 1]


        
