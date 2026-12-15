class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        # 각 쌍을 start → end 간선으로 보면 모든 간선을 한 번씩 지나는 오일러 경로를 찾는 문제다. 히어홀저 알고리즘으로 더 나갈 간선이 없는 정점부터 역순으로 기록한 뒤 뒤집는다. n은 len(pairs)이다
        # 시간 복잡도: O(n)
        graph = defaultdict(list)
        balance = defaultdict(int)  # 진출 차수 - 진입 차수
        for start, end in pairs:
            graph[start].append(end)
            balance[start] += 1
            balance[end] -= 1

        # 진출이 하나 더 많은 정점이 있으면 경로는 반드시 거기서 출발한다. 없으면 오일러 회로라서 어느 정점에서 출발해도 된다
        source = next((node for node, diff in balance.items() if diff == 1), pairs[0][0])

        stack = [source]
        path = []
        while stack:
            if graph[stack[-1]]:
                stack.append(graph[stack[-1]].pop())
            else:
                path.append(stack.pop())
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
