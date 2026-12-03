class Solution:
    def minCost(self, n: int, colors: str, edges: List[List[int]]) -> int:
        # 빨강을 전부 지우는 비용에서 출발해, 빨강으로 남길 연결된 묶음을 고른다. 묶음에 넣는 노드는 빨강이면 비용이 서브트리 크기만큼 줄고 파랑이면 그만큼 늘어나므로, 이 변화량의 합이 최소인 연결된 묶음을 트리 DP로 찾는다
        # 시간 복잡도: O(n)
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        parent = [-1] * n
        order = [0]
        for node in order:  # 순회 중에 뒤로 덧붙여 BFS 순서를 만든다. 뒤집으면 자식이 항상 부모보다 먼저 나온다
            for neighbor in adj[node]:
                if neighbor != parent[node]:
                    parent[neighbor] = node
                    order.append(neighbor)

        size = [1] * n
        change = [0] * n  # change[v] = v가 꼭대기인 연결된 묶음을 빨강으로 남길 때 비용 변화량의 최솟값
        erase_all = 0
        best_change = 0  # 빨강을 하나도 남기지 않는 경우
        for node in reversed(order):
            if colors[node] == 'R':
                erase_all += size[node]
                change[node] -= size[node]
            else:
                change[node] += size[node]
            best_change = min(best_change, change[node])
            if node:
                size[parent[node]] += size[node]
                change[parent[node]] += min(change[node], 0)  # 자식 쪽 묶음은 비용을 줄일 때만 이어 붙인다
        return erase_all + best_change
