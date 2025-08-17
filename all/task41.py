# Merge Two Sorted Lists

# Merge two sorted linked lists and return it as a new list. 
# The new list should be made by splicing together the nodes of the first two lists.

# Definition for singly-linked list
class ListNode(object):
  def __init__(self, x):
    self.val = x
    self.next = None

# Return values in a list
def values(first_node):
    l = []
    cur = first_node
    while cur:
        l.append(cur.val)
        cur = cur.next
    return l

def mergeTwoLists(l1, l2):
    #create new linked list = make a head
    #and while both lists are not empty compare each of them and append the lower one to the next 
    #if it is l1(n) > l1(m) then appeend the rst of n to the new linked list

    head = ListNode(0)
    current = head

    while l1 and l2: 
       if(l1.val > l2.val):
          current.next = l2
          # move to next in l2
          l2 = l2.next 
       else:
          current.next = l1
          # move to next in l2
          l1 = l1.next 
       #move index for the newArr
       current = current.next 
    
    if l1:
       current.next = l1
    else:
       current.next = l2 
    
    return head.next

