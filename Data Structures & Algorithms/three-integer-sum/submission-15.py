class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []

        nums = sorted(nums)
        print(nums)

        for index,num in enumerate(nums):
            l = index + 1
            r = len(nums) - 1
            while l < r:
                sum_3 = num + nums[l] + nums[r]
                if sum_3 == 0 and sorted([num, nums[l], nums[r]]) not in triplets:
                    triplets.append(sorted([num, nums[l], nums[r]]))
                if sum_3 > 0:
                    r -= 1
                else:
                    l += 1
        return triplets

        