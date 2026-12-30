# more pythonic, defaultDict allows to place a default value 
class Solution:

    # go through each word, turn it into letter count
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        Map = defaultdict(list)

        for i in range(len(strs)): 
            # interesting syntax, turned list back into string
            sortedStr = "".join(sorted(strs[i]))
            Map[sortedStr].append(strs[i])
           
    
        # find each one with list longer than 2
        returnList = []
        for key in Map:
            returnList.append(Map[key])
        
        return returnList
            
