class Solution:
    def earliestActivationTimes(self, n: int, edges: List[List[int]], requiredSignals: List[int]) -> List[int]:
        # 다익스트라처럼 신호 도착을 시간순으로 꺼내며 노드마다 도착 횟수를 센다. 노드는 신호를 한 번만 보내므로 같은 (u, v) 간선은 가장 짧은 지연만 남겨, 도착 횟수가 곧 서로 다른 이웃 수가 되게 한다
        # 시간 복잡도: O(n + e log e), e = len(edges)
        min_delay = {}
        for u, v, delay in edges:
            min_delay[u, v] = min(delay, min_delay.get((u, v), delay))
        outgoing = [[] for _ in range(n)]
        for (u, v), delay in min_delay.items():
            outgoing[u].append((v, delay))

        result = [-1] * n
        missing = requiredSignals[:]
        arrivals = []

        def activate(node: int, activated_at: int) -> None:
            result[node] = activated_at
            for neighbor, delay in outgoing[node]:
                heappush(arrivals, (activated_at + delay, neighbor))

        for node in range(n):
            if node == 0 or requiredSignals[node] == 0:  # 신호가 하나도 필요 없는 노드는 기다릴 것이 없어 시각 0에 켜진다
                activate(node, 0)

        while arrivals:
            arrived_at, node = heappop(arrivals)
            if result[node] != -1:
                continue
            missing[node] -= 1
            if missing[node] == 0:
                activate(node, arrived_at)
        return result
