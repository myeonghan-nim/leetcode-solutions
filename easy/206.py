class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 앞에서부터 노드를 하나씩 떼어 이미 뒤집은 부분의 맨 앞에 붙인다
        # 시간 복잡도: O(n)
        previous = None
        while head:
            next_node = head.next  # 연결을 끊기 전에 다음 노드를 붙잡아 둔다
            head.next = previous
            previous = head
            head = next_node
        return previous
