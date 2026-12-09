class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        posAndSpeed = list(zip(position, speed))
        posAndSpeed.sort()

        stk = []

        for i in range(len(posAndSpeed) - 1, -1, -1):

            pos, spd = posAndSpeed[i]

            timeToArrive = (target - pos) / spd

            if stk:

                prevPos, prevSpd = stk[-1]

                prevTimeToArrive = (target - prevPos) / prevSpd
            
                if timeToArrive <= prevTimeToArrive:
                    continue
                
            
            stk.append((pos, spd))

        return len(stk)