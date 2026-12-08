class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # BFS로 한 레벨씩 내려가며 레벨 수를 센다. 노드가 최대 10^4개라 한쪽으로 치우친 트리에서 재귀는 파이썬 기본 재귀 한도(1000)를 넘을 수 있다
        # 시간 복잡도: O(n)
        depth = 0
        queue = deque([root] if root else [])
        while queue:
            depth += 1
            for _ in range(len(queue)):
                node = queue.popleft()
                queue.extend(child for child in (node.left, node.right) if child)
        return depth
