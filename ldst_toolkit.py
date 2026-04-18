# ==========================================
# TASK 1: Dynamic Array
# ==========================================
class DynamicArray:
    def __init__(self, initial_capacity=2):
        self.capacity = initial_capacity  
        self.size = 0                     
        self.array = self._make_array(self.capacity)
        
    def _make_array(self, c):
        return [None] * c
    
    def append(self, x):
        if self.size == self.capacity:
            self._resize(2 * self.capacity)
        self.array[self.size] = x
        self.size += 1
        
    def _resize(self, new_capacity): 
        print(f"--> Resizing array from {self.capacity} to {new_capacity}")
        new_array = self._make_array(new_capacity)
        for i in range(self.size):
            new_array[i] = self.array[i]
        self.array = new_array
        self.capacity = new_capacity
        
    def pop(self):
        if self.size == 0:
            print("Error: empty")
            return None
        last_element = self.array[self.size - 1]
        self.array[self.size - 1] = None
        self.size -= 1
        return last_element
    
    def __str__(self):
        return str([self.array[i] for i in range(self.size)])


# ==========================================
# TASK 2: Linked List Operations
# ==========================================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        new_node = Node(x)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, x):
        new_node = Node(x)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def delete_by_value(self, x):
        if not self.head:
            return
        if self.head.data == x:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next and curr.next.data != x:
            curr = curr.next
        if curr.next:
            curr.next = curr.next.next

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        print(" -> ".join(elements) if elements else "Empty List")


class DNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        
    def insert_at_end(self, x):
        new_node = DNode(x)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        new_node.prev = curr

    def insert_after_node(self, target, x):
        curr = self.head
        while curr and curr.data != target:
            curr = curr.next
        if not curr:
            print(f"Target {target} not found.")
            return
        new_node = DNode(x)
        new_node.next = curr.next
        new_node.prev = curr
        if curr.next:
            curr.next.prev = new_node
        curr.next = new_node

    def delete_at_position(self, pos):
        # 0-based index
        if not self.head:
            return
        curr = self.head
        if pos == 0:
            self.head = curr.next
            if self.head:
                self.head.prev = None
            return
        
        count = 0
        while curr and count != pos:
            curr = curr.next
            count += 1
            
        if not curr:
            return # Out of bounds
            
        if curr.next:
            curr.next.prev = curr.prev
        if curr.prev:
            curr.prev.next = curr.next

    def traverse(self):
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        print(" <-> ".join(elements) if elements else "Empty List")


# ==========================================
# TASK 3: Stack & Queue From Scratch
# ==========================================
class Stack:
    def __init__(self):
        # Using SinglyLinkedList under the hood
        self.list = SinglyLinkedList()

    def push(self, x):
        # O(1) insertion at head
        self.list.insert_at_beginning(x)

    def pop(self):
        # O(1) deletion at head
        if not self.list.head:
            return None
        val = self.list.head.data
        self.list.head = self.list.head.next
        return val

    def peek(self):
        if not self.list.head:
            return None
        return self.list.head.data
        
    def is_empty(self):
        return self.list.head is None

class Queue:
    def __init__(self):
        # SLL logic optimized with head and tail pointers for O(1)
        self.head = None
        self.tail = None

    def enqueue(self, x):
        new_node = Node(x)
        if not self.tail:
            self.head = self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def dequeue(self):
        if not self.head:
            return None
        val = self.head.data
        self.head = self.head.next
        if not self.head:
            self.tail = None
        return val

    def front(self):
        if not self.head:
            return None
        return self.head.data


# ==========================================
# TASK 4: Balanced Parentheses Checker
# ==========================================
def is_balanced(expr):
    stack = Stack()
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in expr:
        if char in mapping.values():  # Opening brackets
            stack.push(char)
        elif char in mapping.keys():  # Closing brackets
            if stack.is_empty() or stack.pop() != mapping[char]:
                return False
                
    return stack.is_empty()


# ==========================================
# MAIN RUNNER (Test Cases)
# ==========================================
if __name__ == "__main__":
    print("--- TASK 1: Dynamic Array ---")
    da = DynamicArray(2)
    for i in range(1, 11):
        da.append(i * 10)
    print(f"After 10 appends: {da}")
    for _ in range(3):
        da.pop()
    print(f"After 3 pops: {da}\n")

    print("--- TASK 2A: Singly Linked List ---")
    sll = SinglyLinkedList()
    sll.insert_at_beginning(3)
    sll.insert_at_end(5)
    sll.insert_at_beginning(1)
    print("After inserts: ", end=""); sll.traverse()
    sll.delete_by_value(3)
    print("After deleting 3: ", end=""); sll.traverse()
    print()

    print("--- TASK 2B: Doubly Linked List ---")
    dll = DoublyLinkedList()
    dll.insert_at_end(10)
    dll.insert_at_end(20)
    dll.insert_at_end(40)
    print("Initial DLL: ", end=""); dll.traverse()
    dll.insert_after_node(20, 30)
    print("After inserting 30 after 20: ", end=""); dll.traverse()
    dll.delete_at_position(1) # Deletes '20' (0-based index)
    print("After deleting index 1: ", end=""); dll.traverse()
    dll.delete_at_position(2) # Deletes '40' (last item)
    print("After deleting last index: ", end=""); dll.traverse()
    print()

    print("--- TASK 3A: Stack ---")
    st = Stack()
    st.push(10); st.push(20)
    print(f"Stack Peek: {st.peek()}")
    print(f"Stack Pop: {st.pop()}")
    print()

    print("--- TASK 3B: Queue ---")
    q = Queue()
    q.enqueue(100); q.enqueue(200)
    print(f"Queue Front: {q.front()}")
    print(f"Queue Dequeue: {q.dequeue()}")
    print()

    print("--- TASK 4: Balanced Parentheses ---")
    tests = ["([])", "([)]", "(((", ""]
    for t in tests:
        # Show empty string explicitly in output
        display_t = '"" (empty string)' if t == "" else f'"{t}"'
        print(f"{display_t} -> {'Balanced' if is_balanced(t) else 'Not balanced'}")