class Node:

    def __init__(self, key=-1, val=0):
        self.next = None
        self.prev = None
        self.val = val
        self.key = key

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.MRU = Node()
        self.LRU = Node()
        self.nodes = {}

        self.MRU.next = self.LRU
        self.LRU.prev = self.MRU
    
    def insert(self, node):
        prev = self.LRU.prev

        prev.next = node
        self.LRU.prev = node

        node.prev = prev
        node.next = self.LRU

    def delete(self, node):
        next = node.next
        prev = node.prev

        node.prev.next = next
        node.next.prev = prev


    def get(self, key: int) -> int:

        if key not in self.nodes:
            return -1
        
        else:
            node = self.nodes[key]
            self.delete(node)
            self.insert(node)
            return node.val
            
            
        

    def put(self, key: int, value: int) -> None:

        if key not in self.nodes:
            node = Node(key=key, val=value)
            self.nodes[key] = node
            self.insert(node)

            if len(self.nodes) > self.capacity:
                nodeToDelete = self.MRU.next
                self.delete(nodeToDelete)
                del self.nodes[nodeToDelete.key]
        
        else:
            node = self.nodes[key]
            self.delete(node)
            self.insert(node)
            node.val = value
        
