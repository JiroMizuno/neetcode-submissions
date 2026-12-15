# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # deal with edge cases
        if head is None:
            return None
        elif head.next is None:
            return head

        prev = head
        cont = True
        curr = head.next
        prev.next = None

        while cont:
            if curr.next is None:
                curr.next = prev                
                return curr 
            nextN = curr.next # get current next node  
            curr.next = prev # set next node to previous
            prev, curr = curr, nextN # change current to next and prev to current
            
            