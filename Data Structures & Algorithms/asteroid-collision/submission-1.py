class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        

        stk = []

        for asteroid in asteroids:

            if asteroid < 0:

                right = asteroid
                while stk and stk[-1] > 0:
                    left = stk[-1]

                    if abs(right) >= abs(left):
                        stk.pop()
                    if abs(right) <= abs(left):
                        right = 0
                        break
                
                if right != 0:
                    stk.append(right)
            else:
                stk.append(asteroid)
        
        return stk

