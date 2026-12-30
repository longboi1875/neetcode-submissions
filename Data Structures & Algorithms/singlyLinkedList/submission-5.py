class LinkedList:

    def __init__(self):
        self.linkedList = []
    
    def get(self, index: int) -> int:
        if index < 0 or index >= len(self.linkedList):
            return -1
        
        return self.linkedList[len(self.linkedList) - 1 - index]

    def insertHead(self, val: int) -> None:
        self.linkedList.append(val)

    def insertTail(self, val: int) -> None:
        self.linkedList.insert(0, val)

    def remove(self, index: int) -> bool:
        if (index < len(self.linkedList)):
            del self.linkedList[len(self.linkedList) - 1 - index]
            return True

        return False

    def getValues(self) -> List[int]:
       returnList = list(self.linkedList); 
       returnList.reverse()
       return returnList
