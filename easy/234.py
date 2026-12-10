class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        # 노드 값을 리스트에 모은 뒤, 뒤집은 리스트와 같은지 비교한다
        # 시간 복잡도: O(n)
        values = []
        while head:
            values.append(head.val)
            head = head.next
        return values == values[::-1]
