class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 한 칸씩 가는 포인터와 두 칸씩 가는 포인터를 함께 움직이면, 빠른 쪽이 끝에 닿을 때 느린 쪽이 가운데에 있다
        # 시간 복잡도: O(n)
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
