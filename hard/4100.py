class Solution:
    def minActivationCost(self, edges: List[List[int]], values: List[int]) -> int:
        # XOR한 값의 1비트 개수 홀짝은 각 값의 1비트 개수 홀짝을 XOR한 것과 같다. 그래서 1비트가 홀수 개인 노드를 짝수 개 지나는 경로의 최소 비용을 트리 DP로 구한다. 경로는 가장 위 노드에서 만나는 두 갈래로 나눠 센다
        # 시간 복잡도: O(n)
        n = len(values)
        adj = [[] for _ in range(n)]
        for u, v, cost in edges:
            adj[u].append((v, cost))
            adj[v].append((u, cost))

        parent = [-1] * n
        parent_cost = [0] * n
        order = [0]
        for node in order:  # 순회 중에 뒤로 덧붙여 BFS 순서를 만든다. 뒤집으면 자식이 항상 부모보다 먼저 나온다
            for neighbor, cost in adj[node]:
                if neighbor != parent[node]:
                    parent[neighbor] = node
                    parent_cost[neighbor] = cost
                    order.append(neighbor)

        parity = [value.bit_count() & 1 for value in values]
        down = [[inf] * n, [inf] * n]  # down[q][v] = v에서 아래로만 내려가는 경로(v 혼자 포함) 중 홀수 노드 수의 홀짝이 q인 것의 최소 비용
        for node in range(n):
            down[parity[node]][node] = 0

        best = inf
        for node in reversed(order[1:]):
            above = parent[node]
            branch = [parent_cost[node] + down[0][node], parent_cost[node] + down[1][node]]
            # 부모 쪽 경로와 이 갈래의 홀짝이 같아야 합쳐서 짝수가 된다. 갈래를 부모에 반영하기 전에 비교해야 같은 갈래를 두 번 쓰지 않는다
            best = min(best, down[0][above] + branch[0], down[1][above] + branch[1])
            for q in (0, 1):
                merged = q ^ parity[above]
                down[merged][above] = min(down[merged][above], branch[q])
        return -1 if best == inf else best
