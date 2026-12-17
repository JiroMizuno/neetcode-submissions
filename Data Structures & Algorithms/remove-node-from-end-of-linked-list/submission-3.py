# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # deal with edge case
        if head.next is None and n == 1:
            return None

        def recur(head, n):
            # if end, count back from here
            if head.next is None:
                return n-1
            
            s = recur(head.next, n)
            if s == 0 and head.next:
                head.next = head.next.next
            elif s == 0:
                head.next = None
            
            return s-1
            
        s = recur(head.next,n)
        if s == 1:
            head = head.next
        elif s == 0 and head.next:
            head.next = head.next.next
        elif s == 0:
            head.next = None
        return head
