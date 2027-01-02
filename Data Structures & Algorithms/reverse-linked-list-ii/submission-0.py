# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)

        #1) reach node at position left
        leftPrev,current = dummy,head
        for i in range(left-1):
            leftPrev = current
            current = current.next
        
        # now current = left, leftprev = node before left
        # reverse from left to right
        prev = None
        for i in range(right-left+1):
            reverse = current.next
            current.next = prev
            prev = current
            current = reverse
        
        # phase 3:
        leftPrev.next.next = current
        leftPrev.next = prev
        return dummy.next


        