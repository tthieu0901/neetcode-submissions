# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverse(head):
            if head == None or head.next == None:
                return head
            tail = reverse(head.next)
            head.next.next = head
            head.next = None
            return tail

        return reverse(head)