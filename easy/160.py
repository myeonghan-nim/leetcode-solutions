class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        # 두 포인터가 자기 리스트 끝에 닿으면 상대 리스트의 머리로 옮겨 가면, 둘 다 A 길이 + B 길이만큼 걸은 뒤 교차점에서 만나고 교차점이 없으면 함께 None에 닿는다
        # 시간 복잡도: O(m + n)
        a, b = headA, headB
        while a is not b:
            a = a.next if a else headB
            b = b.next if b else headA
        return a
