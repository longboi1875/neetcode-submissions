class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # brute force solution, iterate through whole list and count number 
        # then iterate through dictionary to find k most 
        # sort dictionary by elements

        map = defaultdict(int)

        for i in range(len(nums)):
            map[nums[i]] += 1


        # sort the dictionary
        sorted_keys = sorted(map, key=map.get, reverse=True)
        return sorted_keys[:k]


