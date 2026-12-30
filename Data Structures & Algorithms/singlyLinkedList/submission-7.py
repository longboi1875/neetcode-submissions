from typing import List


class Node:
    def __init__(self, val: int):
        self.val = val
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def get(self, index: int) -> int:
        if index < 0:
            return -1

        current = self.head

        for i in range(index):
            if current is None:
                return -1

            current = current.next

        if current is None:
            return -1

        return current.val

    def insertHead(self, val: int) -> None:
        newNode = Node(val)
        newNode.next = self.head
        self.head = newNode

        if self.tail is None:
            self.tail = newNode

    def insertTail(self, val: int) -> None:
        newNode = Node(val)

        if self.tail is None:
            self.head = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            self.tail = newNode

    def remove(self, index: int) -> bool:
        if index < 0 or self.head is None:
            return False

        # Removing the head
        if index == 0:
            self.head = self.head.next

            if self.head is None:
                self.tail = None

            return True

        # Traverse to the node before the target
        current = self.head

        for i in range(index - 1):
            current = current.next

            if current is None:
                return False

        if current.next is None:
            return False

        # Update tail if removing the last node
        if current.next == self.tail:
            self.tail = current

        # Skip the target node
        current.next = current.next.next

        return True

    def getValues(self) -> List[int]:
        values = []
        current = self.head

        while current is not None:
            values.append(current.val)
            current = current.next

        return values