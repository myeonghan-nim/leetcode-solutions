class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 더미 노드에서 출발해 바로 뒤의 두 노드를 서로 바꿔 잇고, 바뀐 쌍의 뒤쪽 노드로 건너가 같은 일을 되풀이한다. 값은 건드리지 않고 연결만 바꾼다
        # 시간 복잡도: O(n)
        dummy = ListNode(0, head)
        previous = dummy
        while previous.next and previous.next.next:
            first = previous.next
            second = first.next

            first.next = second.next
            second.next = first
            previous.next = second

            previous = first  # 자리를 바꾼 뒤에는 first가 쌍의 뒤쪽에 있다

        return dummy.next
