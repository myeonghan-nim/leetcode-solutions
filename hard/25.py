class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # 묶음 바로 앞 노드에서 k칸을 먼저 가 보아 노드가 k개 남았는지 확인하고, 남았으면 그 묶음만 뒤집어 앞뒤에 다시 잇는다. 모자라면 남은 노드는 그대로 두고 끝낸다
        # 시간 복잡도: O(n)
        dummy = ListNode(0, head)
        group_previous = dummy
        while True:
            group_last = group_previous
            for _ in range(k):
                group_last = group_last.next
                if not group_last:
                    return dummy.next

            group_first = group_previous.next
            group_next = group_last.next

            previous = group_next  # None이 아니라 group_next에서 시작해야 뒤집힌 묶음의 끝이 다음 묶음에 이어진다
            current = group_first
            while current is not group_next:
                following = current.next
                current.next = previous
                previous = current
                current = following

            group_previous.next = group_last
            group_previous = group_first  # 뒤집은 뒤에는 group_first가 묶음의 마지막 노드다
