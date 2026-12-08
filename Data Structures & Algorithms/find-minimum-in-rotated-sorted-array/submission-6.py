class Solution:
    def findMin(self, nums: List[int]) -> int:

        l = 0
        r = len(nums) - 1        
        while l < r:
            if nums[(l + r) // 2] > nums[r]:
                l = (l + r) // 2  + 1
            else:
                r = (l + r) // 2 
        return nums[r]
            
            
        