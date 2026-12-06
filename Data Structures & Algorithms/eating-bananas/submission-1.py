import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k_min = 1
        k_max = max(piles)
        

        while k_min < k_max:
            k = (k_min + k_max) // 2
            hours = 0
            for p in piles:
                hours += math.ceil(p / k)
            if hours <= h:
                k_max = k
            else:
                k_min = k + 1
        return k_min

                

                


        