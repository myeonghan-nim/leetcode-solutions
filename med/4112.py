class Solution:
    def maxScore(self, parent: List[int], op: List[int], score: List[int]) -> int:
        # 트리 DP. best[v] = v의 서브트리가 조상에게 지워지지 않을 때 그 안에서 남길 수 있는 최대 점수 합. 자식 서브트리끼리는 서로 영향을 주지 않으므로, 자식들의 best를 모두 더한 뒤 지울 자식 하나의 몫만 뺀다
        # 시간 복잡도: O(n)
        n = len(parent)
        children = [[] for _ in range(n)]
        for node in range(1, n):
            children[parent[node]].append(node)

        order = [0]
        for node in order:  # 순회 중에 뒤로 덧붙여 BFS 순서를 만든다. 뒤집으면 자식이 항상 부모보다 먼저 나온다
            order.extend(children[node])

        best = score[:]
        for node in reversed(order):
            if children[node]:
                child_values = [best[child] for child in children[node]]
                lowest = min(child_values)
                # 반드시 지워야 하면 가장 작은 몫을 포기하고, 선택이면 그 몫이 음수일 때만 지운다
                best[node] += sum(child_values) - (lowest if op[node] else min(lowest, 0))
        return best[0]
