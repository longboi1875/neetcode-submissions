class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # difference, and find difference
        differences = {}

        for i in range(len(nums)): 
            differences[nums[i]] =  i


        difference = nums
        for i in range(len(nums)): 
            difference = target - nums[i]
            if difference in differences and differences[difference] != i: 
                return [i, differences[difference]]
            