class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    node: Node = None
    count: int = 0
    def __init__(self):
        self.node = None

    def append(self, data):
        new_node = Node(data)
        if not self.node:
            self.node = new_node
            return
        last = self.node
        while last.next:
            last = last.next
        last.next = new_node
        self.count += 1
    def display(self):
        current = self.node
        print(current.data)
        while current:
            current = current.next
    def next(self):
        if self.node:
            self.node = self.node.next

    def get_last(self):
        current = self.node
        while current and current.next:
            current = current.next
        return current.data if current else None
    
    
    def remove(self, index):
        if index < 0 or index >= self.count:
            return
        if index == 0:
            self.node = self.node.next
            self.count -= 1
            return
        current = self.node
        prev = None
        count = 0
        while current and count < index:
            prev = current
            current = current.next
            count += 1
        if current:
            prev.next = current.next
            self.count -= 1
    def insert(self, index, data):
        if index < 0 or index > self.count:
            return
        new_node = Node(data)
        if index == 0:
            new_node.next = self.node
            self.node = new_node
            self.count += 1
            return
        current = self.node
        prev = None
        count = 0
        while current and count < index:
            prev = current
            current = current.next
            count += 1
        if current:
            prev.next = new_node
            new_node.next = current
            self.count += 1
    def remove_last(self):
        if not self.node:
            return
        if not self.node.next:
            self.node = None
            self.count -= 1
            return
        current = self.node
        while current.next and current.next.next:
            current = current.next
        current.next = None
        self.count -= 1

    
    def size(self):
        return self.count
    def display_list(self):
        current = self.node
        elements = []
        while current:
            elements.append(current.data)
            current = current.next
        return elements
    def get_last_node(self):
        current = self.node
        while current and current.next:
            current = current.next
        return current
    

list1 = [1,2,3,4,5,6,7,8,9]
def lab1(list1):
    linkList = LinkedList()
    for i in list1:
        linkList.append(i)
    print(linkList.display_list())
    n = linkList.size()
    range_l = n//2
    i=1
    while i<=range_l+1:
        linkList.insert(i,linkList.get_last())
        print(linkList.display_list())
        linkList.remove_last()
        i+=2
        
    print(linkList.display_list())
    return linkList
lab1(list1)

        
        
           
    



    
        