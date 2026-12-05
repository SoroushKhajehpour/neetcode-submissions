class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        car_pairs = [[i, j] for i, j in zip(position, speed)]

        fleets = []
        for pair in sorted(car_pairs, reverse=True):
            time = ((target - pair[0]) / pair[1])
            if not fleets or time > fleets[-1]:
                fleets.append(time)
        return len(fleets)
