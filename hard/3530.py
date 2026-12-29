class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # 처리한 노드의 집합을 비트마스크로 나타내고, 집합마다 최대 이익을 기억하며 노드를 하나씩 더해 간다. 선행 노드와 후속 노드가 모두 같은 노드끼리는 자리를 바꿔도 되므로 점수가 낮은 쪽을 먼저 두도록 정해 살펴볼 집합을 줄인다
        # 시간 복잡도: O(2^n·n)
        predecessors = [0] * n
        successors = [0] * n
        for u, v in edges:
            predecessors[v] |= 1 << u
            successors[u] |= 1 << v

        twins = defaultdict(list)
        for node in range(n):
            twins[predecessors[node], successors[node]].append(node)
        for group in twins.values():
            group.sort(key=lambda node: score[node])
            for earlier, later in zip(group, group[1:]):
                predecessors[later] |= 1 << earlier

        # required는 노드 자신과 선행 노드의 비트다. 그중 아직 처리하지 않은 것이 자신뿐일 때 그 노드를 다음 차례에 둘 수 있다
        nodes = [(1 << node, predecessors[node] | 1 << node, score[node]) for node in range(n)]
        best = {0: 0}
        for position in range(1, n + 1):
            next_best = {}
            for mask, profit in best.items():
                unprocessed = ~mask
                for bit, required, node_score in nodes:
                    if required & unprocessed == bit:
                        new_mask = mask | bit
                        new_profit = profit + node_score * position
                        if new_profit > next_best.get(new_mask, 0):
                            next_best[new_mask] = new_profit
            best = next_best
        return best[(1 << n) - 1]
