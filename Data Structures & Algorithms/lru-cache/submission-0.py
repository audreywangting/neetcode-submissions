# hashmap + doubly linked list to meet O(1) time

# hashmap: key -> node, 不用 traverse linked list，可以直接用 O(1) 找到指定的 node, 所以存 node(即linked list裡面的node)
# doubly linked list: maintain時間關係，最左邊的node最久沒用，最右邊是最近用

class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache: # 管理整條 linked list 的物件
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {} # hashmap to use

        # dummyhead, won't save any info
        # left.next 永遠是最久沒用的 node
        # right.prev 永遠是最近用的 node
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        
        self.left.next = self.right
        self.right.prev = self.left
    
    # count as used when called "get" & "put"
    # >> 這樣每次都要把 node move to the most right
    # move 包含 (1)remove 移除node + (2)insert 插入到最右邊

    def remove(self, node):
        # 前面的node.next指向下一個node, prev指向上一個node
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def insert(self, node):
        # 最右邊的前一個node.next指向這個node, right.prev指向這個node
        prev = self.right.prev
        prev.next = node

        node.prev = prev
        node.next = self.right
        self.right.prev = node


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        # use hashmap to find the node
        node = self.cache[key]

        # 更新node順序
        self.remove(node)
        self.insert(node)
        
        return node.val


    def put(self, key: int, value: int) -> None:
        # 1. 如果key 存在
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.remove(node)
            self.insert(node)

        # 2. 如果key 不存在
        else:
            node = Node(key, value)
            self.cache[key] = node
            self.insert(node)

        # 3. 如果 capacity超過了，移除LRU node
        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru) # 移除 Linked List 裡的連結
            del self.cache[lru.key] # 刪除 hashmap 裡的node

