class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # 각 리스트의 맨 앞 노드만 최소 힙에 넣어 두고, 가장 작은 노드를 꺼내 결과 뒤에 붙인 다음 그 리스트의 다음 노드를 힙에 넣는다. 힙에는 항상 k개 이하만 들어 있다
        # 시간 복잡도: O(N log k), N = 전체 노드 수, k = len(lists)
        # 힙에는 노드 대신 (값, 리스트 번호)를 넣는다. ListNode는 크기 비교가 안 되어서 값이 같을 때 오류가 나기 때문이다
        heap = [(node.val, index) for index, node in enumerate(lists) if node]
        heapify(heap)

        dummy = ListNode()
        current = dummy
        while heap:
            _, index = heappop(heap)
            node = lists[index]
            current.next = node
            current = node
            lists[index] = node.next  # lists[index]는 그 리스트에서 아직 붙이지 않은 첫 노드를 가리킨다
            if node.next:
                heappush(heap, (node.next.val, index))

        return dummy.next
