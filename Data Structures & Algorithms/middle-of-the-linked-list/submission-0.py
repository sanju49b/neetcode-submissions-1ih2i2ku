# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        left = head
        right = head
        while left:
            if (right.next) and (right.next.next is None):
                left = left.next
                return left
            elif (right.next is None):
                return left
            else:
                left = left.next
                right = right.next.next