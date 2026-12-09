class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        matching = {}
        seen = set()
        for index, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return [matching[diff], index]
            matching[num] = index
            seen.add(num)

        


    
