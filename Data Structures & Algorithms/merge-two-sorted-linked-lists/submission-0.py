# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        current1 = list1
        current2 = list2
        current3 = dummy
        while current1 and current2:
            if current1.val == current2.val:
                current3.next = current1
                current1 = current1.next
                current3 = current3.next
                current3.next = current2
                current2 = current2.next
                current3= current3.next
            elif current1.val > current2.val:
                current3.next = current2
                current2 = current2.next
                current3 = current3.next
            else:
                current3.next = current1
                current1 = current1.next
                current3 = current3.next
        while (current1 != None) and (current2 == None):
            current3.next = current1
            current1 = current1.next
            current3 = current3.next
        
        while (current2 != None) and (current1 == None):
            current3.next = current2
            current2 = current2.next
            current3 = current3.next

        return dummy.next
        

        