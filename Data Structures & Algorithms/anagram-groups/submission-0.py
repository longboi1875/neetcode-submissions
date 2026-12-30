class Solution:
    # go through each word, turn it into letter count
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        Map = {}
        for i in range(len(strs)): 
            sortedStr = "".join(sorted(strs[i]))
            if sortedStr in Map: 
                Map[sortedStr].append(strs[i]); 
            else:
                Map[sortedStr] = [strs[i]]
    
        # find each one with list longer than 2
        returnList = []
        for key in Map:
            returnList.append(Map[key])
        
        return returnList
            
