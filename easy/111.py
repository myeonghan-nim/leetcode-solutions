class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        # BFS로 레벨 순서대로 내려가다가 처음 만나는 리프의 레벨이 곧 최소 깊이이므로, 그 아래는 보지 않고 바로 끝낸다
        # 시간 복잡도: O(n)
        if root is None:
            return 0
        queue = deque([(root, 1)])
        while queue:
            node, depth = queue.popleft()
            if not (node.left or node.right):
                return depth
            queue.extend((child, depth + 1) for child in (node.left, node.right) if child)
