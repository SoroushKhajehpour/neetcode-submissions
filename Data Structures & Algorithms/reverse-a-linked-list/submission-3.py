# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:  
            prev = head
            curr = head
            while curr:
                if curr == head:
                    curr = prev.next
                    prev.next = None
                else:
                    tmp = curr.next
                    curr.next = prev
                    prev = curr
                    curr = tmp
            return prev


                

