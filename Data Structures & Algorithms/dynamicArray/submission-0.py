class DynamicArray:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.arr = [0] * capacity

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.size >= self.capacity: 
            self.resize()

        self.arr[self.size] = n
        self.size += 1

    def popback(self) -> int:
        returnValue = self.arr[self.size - 1]
        self.size -= 1
        # don't acc need to set value to 0
        return self.arr[self.size]

    def resize(self) -> None:
        self.capacity = 2 * self.capacity
        arrNew = [0] * self.capacity

        for i in range(self.size):
            arrNew[i] = self.arr[i]
            
        self.arr = arrNew

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity