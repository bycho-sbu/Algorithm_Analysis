from collections import deque

class MyStack(object):
    def __init__(self):
        """
        Initialize your data structure here.
        """ 
        self.queue = deque()
        
    def push(self, x):
        """
        Push element x onto stack.
        :type x: int
        :rtype: void
        since we have to reverse the stack and append the elements,
        append the x and from that x append all the elements prev of x 
        """      
        self.queue.append(x)
        for _ in range(len(self.queue - 1)):
            self.queue.append(self.queue.popleft())
        
        
    def pop(self):
        """
        Removes the element on top of the stack and returns that element.
        :rtype: int
        element in the front which is the first element
        """
        return self.queue.popleft()
    def top(self):
        """
        Get the top element.
       :rtype: int
       same as pop
        """
        return self.queue[0]
    def empty(self):
        """
        Returns whether the stack is empty.
        :rtype: bool
        """
        return not self.queue


    


# Example usage
def main():
    stack = MyStack()
    
    stack.push(1)
    stack.push(2)
    print(stack.top())   # Expected output: 2
    print(stack.pop())   # Expected output: 2
    print(stack.empty()) # Expected output: False
    
    stack.push(3)
    print(stack.top())   # Expected output: 3
    print(stack.pop())   # Expected output: 3
    print(stack.pop())   # Expected output: 1
    print(stack.empty()) # Expected output: True

if __name__ == "__main__":
    main()
