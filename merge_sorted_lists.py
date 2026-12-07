from typing import List, Optional


# Given the heads of two sorted linked lists, merge them into one list in
# non-decreasing order. Reuse the original nodes by rearranging their links,
# then return the head of the merged list.
class ListNode:
    def __init__(self, val: int = 0, next_node: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next: Optional["ListNode"] = next_node


def merge_two_lists(
    list1: Optional[ListNode], list2: Optional[ListNode]
) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy

    while list1 is not None and list2 is not None:
        if list1.val <= list2.val:
            tail.next = list1
            tail = list1
            list1 = list1.next
        else:
            tail.next = list2
            tail = list2
            list2 = list2.next

    tail.next = list1 if list1 is not None else list2
    return dummy.next


def make_linked_list(values: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy

    for value in values:
        node = ListNode(value)
        tail.next = node
        tail = node

    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    values = []

    while head is not None:
        values.append(head.val)
        head = head.next

    return values


if __name__ == "__main__":
    list1 = make_linked_list([1, 2, 4])
    list2 = make_linked_list([1, 3, 4])
    merged = merge_two_lists(list1, list2)
    print("Merged list:", linked_list_to_list(merged))
