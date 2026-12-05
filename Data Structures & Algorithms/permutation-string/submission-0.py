class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        counts1 = defaultdict(int)
        counts2 = defaultdict(int)

        matches = 26

        for c in s1:
            counts1[c] += 1

            if counts1[c] == 1:
                matches -= 1
            
        l = 0
        for r in range(len(s2)):

            rightChar = s2[r]

            counts2[rightChar] += 1

            if counts2[rightChar] == counts1[rightChar]:
                matches += 1
            
            leftChar = s2[l]
            if r - l + 1 > len(s1):
                counts2[leftChar] -= 1

                if counts2[leftChar] == counts1[leftChar] - 1:
                    matches -= 1

                l += 1
            
            if matches == 26:
                return True
        
        return False
        
