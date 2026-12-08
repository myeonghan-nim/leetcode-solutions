class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # 한 칸씩 가는 slow와 두 칸씩 가는 fast를 함께 보내면, 사이클이 있을 때 fast가 slow를 반드시 따라잡고 없으면 fast가 끝에 닿는다
        # 시간 복잡도: O(n)
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
