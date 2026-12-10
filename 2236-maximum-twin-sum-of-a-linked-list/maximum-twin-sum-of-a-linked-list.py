# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        new_head = None
        current = head
        list_length = 0
        
        while current is not None:
            list_length += 1
            new_node = ListNode(current.val)
            new_node.next = new_head
            new_head = new_node
            current = current.next

        other_current1 = head
        other_current2 = new_head
        index_1 = 0
        index_2 = list_length - 1
        max_twin_sum = 0
        while index_1 < index_2:
            current_twin_sum = other_current1.val + other_current2.val
            if current_twin_sum > max_twin_sum:
                max_twin_sum = current_twin_sum
            other_current1 = other_current1.next
            other_current2 = other_current2.next
            index_1 += 1
            index_2 -= 1

        return max_twin_sum
