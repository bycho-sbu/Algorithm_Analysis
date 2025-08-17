# Task #2-1
# Implement Queue using Stacks
# Implement the following operations of a queue using stacks.

# push(x): Push element x to the back of queue.
# pop(): Removes the element from in front of queue.
# peek(): Get the front element.
# empty(): Return whether the queue is empty.

# Notes:
# You must use only standard operations of a stack -- 
# which means only push to top, peek/pop from top, 
# size, and is empty operations are valid.
# Depending on your language, stack may not be supported natively. 
# You may simulate a stack by using a list or deque (double-ended queue),
# as long as you use only standard operations of a stack.
# You may assume that all operations are valid 
# (for example, no pop or peek operations will be called on an empty queue).
class MyQueue(object):
    def __init__(self):
        """
        Initialize your data structure here.
        """     
        self.stack1 = []
        self.stack2 = []
    def push(self, x):
        """
        Push element x to the back of queue.
        :type x: int
        :rtype: void
        pop the elements in the stack until empty and append the items back along with x
        """      
        self.stack1.append(x)
            
    def pop(self):
        """
        Removes the element from in front of queue and returns that element.
        :rtype: int
        [4]         [1,2,3,4]
        [3]
        [2]
        [1]
        same as stack
        """ 
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2.pop()
            
        
    def peek(self):
        """
        while stack2 dequeing stack is empty 
        we want to transfer all the elements in stack1 over to stack2
        then peek at the last element
        [1,2,3,4]
        [4,3,2,1]
        access 1
        """
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
        return self.stack2[-1]
    def empty(self):
        return not self.stack1 and not self.stack2.pop
    

 
