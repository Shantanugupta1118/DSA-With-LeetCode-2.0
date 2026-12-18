# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        # def reverse_ll(head, node):
        #     if not head:
        #         return node
        #     temp = head.next
        #     head.next = node
        #     return reverse_ll(temp, head)
        # return reverse_ll(head, None)


        curr = head
        prev = None
        next = None

        while curr is not None:
            next = curr.next
            curr.next = prev

            prev = curr
            curr = next
        return prev