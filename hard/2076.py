class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        # 친구 그룹을 유니온-파인드로 묶고, 그룹 대표마다 '합치면 안 되는 그룹의 대표' 집합을 들고 다닌다. 요청은 상대 대표가 그 집합에 있는지만 보면 되고, 합칠 때는 작은 집합을 큰 집합으로 옮긴다
        # 시간 복잡도: O(n + (r + q) log n), r = len(restrictions), q = len(requests)
        parent = list(range(n))
        banned = [set() for _ in range(n)]  # banned[대표] = 이 그룹과 합치면 안 되는 그룹의 대표들 (항상 양방향으로 유지)
        for x, y in restrictions:
            banned[x].add(y)
            banned[y].add(x)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        result = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            if root_u == root_v:  # 이미 같은 그룹이면 새로 어길 제한이 없다
                result.append(True)
                continue
            if root_v in banned[root_u]:
                result.append(False)
                continue
            if len(banned[root_u]) < len(banned[root_v]):
                root_u, root_v = root_v, root_u  # 금지 집합이 작은 쪽을 옮겨야 전체 이동 횟수가 O(r log r)로 묶인다
            parent[root_v] = root_u
            for other in banned[root_v]:  # root_v를 가리키던 금지 관계를 새 대표 root_u로 바꿔 단다
                banned[other].remove(root_v)
                banned[other].add(root_u)
                banned[root_u].add(other)
            result.append(True)
        return result
