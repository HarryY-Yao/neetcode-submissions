class LRUCache:
    class Node:
        def __init__(self, key, value):
            self.pair = (key, value)
            self.prev = None
            self.next = None

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = self.tail = None
        self.length = 0
        self.hashmap = {}
    
    def get(self, key: int) -> int:
        if key in self.hashmap:
            curr = self.hashmap[key]
            self._remove(curr)
            self._appendToTail(curr)
            return curr.pair[1]
        else:
            return -1
    
    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            curr = self.hashmap[key]
            curr.pair = (key, value)
            self._remove(curr)
            self._appendToTail(curr)
        else:
            newNode = self.Node(key, value)
            self.hashmap[key] = newNode
            self._appendToTail(newNode)
            if self.length == self.capacity + 1:
                self.hashmap.pop(self._popleft().pair[0], None)
    
    def _appendToTail(self, node):
        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        self.length += 1

    def _remove(self, node):
        if self.length == 1:
            self.head = self.tail = None
        elif self.head == node:
            self._popleft()
            return node
        elif self.tail == node:
            temp = node.prev
            self.tail = node.prev
            temp.next = None
            node.prev = None
        else:
            node.prev.next = node.next
            node.next.prev = node.prev
        self.length -= 1
        return node

    def _popleft(self):
        if self.length == 1:
            temp = self.head
            self.head = self.tail = None
            self.length -= 1
            return self.head
        else:
            self.head.next.prev = None
            temp = self.head
            self.head = self.head.next
            self.length -= 1
            return temp

        

        
