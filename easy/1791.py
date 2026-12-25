class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        # 중심 노드는 모든 간선에 들어 있으므로, 첫 간선의 두 노드 중 둘째 간선에도 나오는 쪽이 중심이다
        # 시간 복잡도: O(1)
        u, v = edges[0]
        return u if u in edges[1] else v
