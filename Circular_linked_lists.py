class Node:
    # Node for Singly Circular Linked List
    def __init__(self,data):
        self.data = data
        self.next = None


class SinglyCircularLinkedList:
    def __init__(self):
        # Initiaizing a SCLL with only a "last" pointer
        self.last = None
        self.count = 0

    def is_empty(self):
        return self.last is None
    
    def __len__(self):
        return self.count
    
    def insert_at_beginning(self,data):
        # Insert at the beginning 
        new_node = Node(data)
        self.count += 1
        
        if self.is_empty():
            self.last = new_node
            new_node.next = new_node

        else:
            new_node.next = self.last.next
            self.last.next = new_node
    
    # We also need insert at middle

    def insert_at_end(self,data):
        # Inserting at the end
        new_node = Node(data)
        self.count += 1

        if self.is_empty():
            self.last = new_node
            new_node.next = new_node

        else:
            new_node.next = self.last.next
            self.last.next = new_node
            self.last = new_node

    def delete_by_key(self,key):
        if self.is_empty():
            return False
        
        prev = self.last
        current = self.last.next

        for _ in range(self.count):
            if current.data == key:
                if self.count == 1:
                    self.last = None

                else:
                    prev.next = current.next
                    if current == self.last:
                        self.last = prev

                self.count -= 1
                return True
            
            prev = current
            current = current.next
        
        return False
    

    def traverse(self):
        if self.is_empty():
            print("SCLL : Empty")
            return
        
        print("SCLL:",end=" ")
        current = self.last.next

        while True:
            print("current.data : ",end=" -> ")
            current = current.next

            if current == self.last.next:
                break

        print(f"Back to {current.data}")

    def to_list(self):
        if self.is_empty():
            return []
        result = []
        current = self.last.next

        while True:
            result.append(current.data)
            current = current.next

            if current == self.last.next:
                break

        return result
    

# Illustrate test cases fro singly circular linked list
if __name__ == "__main__":
    print("\nCASE 1: Insert at end into Empty List")
    s = SinglyCircularLinkedList()
    s.insert_at_end(10)
    print("Expected: [10] (single node pointing to itself)")
    print("Actual:",s.to_list())

    print("\nCASE 2: Insert at beginning ito Non Empty List")
    s.insert_at_beginning(5)
    print("Expected: [5,10]")
    print("Actaul", s.to_list())

    print("\nCASE 3: Insert at end into None Empty List")
    s.insert_at_end(20)
    print("Expected: [5,10,20]")
    print("Actaul:",s.to_list())

    print("\nCASE 4: Delete Head")
    s.delete_by_key(5)
    print("Expected: [10,20] (new_head = 10)")
    print("Actual : ",s.to_list())

    print("\nCASE 5: Delete Middle Node")
    s.delete_by_key(10)
    print("Expected: [20]")
    print("Actual:",s.to_list())

    print("\nCASE 6: Delete Only Node")
    s.delete_by_key(20)
    print("Expected: [] (empty list)")
    print("Actual:" , s.to_list())

    print("\nCASE 7: Delet from Empty list")
    print("Delete success? ->", s.delete_by_key(30))

    print("\nCASE 8: Insert again and deletd Last Node specifically")
    s.insert_at_end(1)
    s.insert_at_end(2)
    s.insert_at_end(3)
    print("Initial list:", s.to_list())
    print("Deleting tail = 3 (Which is the last pointer)")
    s.delete_by_key(3)
    print("Expected: [1,2] and last point now is 2")
    print("Actual:", s.to_list())

    print("\nCASE 9: Delete None Existing Key")
    print("Delete success? ->", s.delete_by_key(4))
    print("List unchanged", s.to_list())

    print("\nCASR 10: Traverse Demonstration")
    s.traverse()


        
    
    