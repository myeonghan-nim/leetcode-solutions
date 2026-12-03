class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # 그룹 없는 아이템마다 혼자 쓰는 새 그룹을 주고, 아이템 그래프와 그룹 그래프를 각각 위상 정렬한다. 아이템 순서대로 그룹별 통에 담은 뒤 통을 그룹 순서대로 이어 붙인다
        # 시간 복잡도: O(n + m + e), e = beforeItems에 담긴 관계의 수
        group_of = group[:]
        group_count = m
        for item in range(n):
            if group_of[item] == -1:
                group_of[item] = group_count
                group_count += 1

        item_next = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_next = [[] for _ in range(group_count)]
        group_indegree = [0] * group_count
        for item, predecessors in enumerate(beforeItems):
            for predecessor in predecessors:
                item_next[predecessor].append(item)
                item_indegree[item] += 1
                if group_of[predecessor] != group_of[item]:  # 같은 그룹 안의 관계까지 넣으면 그룹 그래프에 자기 자신으로 가는 간선이 생겨 사이클로 오판한다
                    group_next[group_of[predecessor]].append(group_of[item])
                    group_indegree[group_of[item]] += 1

        def topo_sort(next_nodes: List[List[int]], indegree: List[int]) -> List[int]:
            order = [node for node, degree in enumerate(indegree) if degree == 0]
            for node in order:  # 순회 중에 뒤로 덧붙여 리스트를 큐처럼 쓴다
                for next_node in next_nodes[node]:
                    indegree[next_node] -= 1
                    if indegree[next_node] == 0:
                        order.append(next_node)
            return order if len(order) == len(indegree) else []  # 사이클에 걸린 노드는 진입 차수가 0이 되지 못해 빠진다

        item_order = topo_sort(item_next, item_indegree)
        group_order = topo_sort(group_next, group_indegree)
        if not item_order or not group_order:
            return []

        members = [[] for _ in range(group_count)]
        for item in item_order:
            members[group_of[item]].append(item)
        return [item for group_id in group_order for item in members[group_id]]
