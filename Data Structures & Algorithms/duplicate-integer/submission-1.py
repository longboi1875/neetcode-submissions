class Solution:
    # finding duplicates
    # keep a hashmap of values seen in the array 
    def hasDuplicate(self, nums: List[int]) -> bool:
        vals = {}
        for val in nums:
            if val in vals: 
                vals[val] += 1
                if vals[val] > 1:
                    return True;
            else: 
                vals[val] = 1

        return False;
