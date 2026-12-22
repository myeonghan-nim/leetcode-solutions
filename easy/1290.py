class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        # 앞 노드가 높은 자리이므로, 노드를 지날 때마다 지금까지의 값을 두 배로 늘리고 새 비트를 더한다
        # 시간 복잡도: O(n)
        value = 0
        while head:
            value = value * 2 + head.val
            head = head.next
        return value
