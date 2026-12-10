class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        # 헤드 앞에 더미 노드를 두면 헤드를 지우는 경우도 따로 다루지 않고, 다음 노드가 val이면 건너뛰어 잇는다
        # 시간 복잡도: O(n)
        dummy = ListNode(next=head)
        current = dummy

        while current.next:
            if current.next.val == val:
                current.next = current.next.next  # 새로 이어진 다음 노드도 val일 수 있어 current는 그대로 둔다
            else:
                current = current.next

        return dummy.next
