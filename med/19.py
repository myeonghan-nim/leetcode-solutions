class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # 앞선 포인터를 n칸 먼저 보낸 뒤 두 포인터를 함께 옮기면, 앞선 포인터가 마지막 노드에 닿을 때 뒤따르는 포인터는 지울 노드의 바로 앞에 선다
        # 시간 복잡도: O(L), L = 리스트 길이
        dummy = ListNode(0, head)  # 지울 노드가 head일 때도 그 앞 노드가 있도록 둔다
        fast = slow = dummy
        for _ in range(n):
            fast = fast.next

        while fast.next:
            fast = fast.next
            slow = slow.next

        slow.next = slow.next.next

        return dummy.next
