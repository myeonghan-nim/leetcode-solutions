class Solution:
    def maxDepth(self, root: 'Node') -> int:
        # 레벨 순서로 한 층씩 내려가며, 내려간 층의 수를 깊이로 센다
        # 시간 복잡도: O(n)
        depth = 0
        level = [root] if root else []
        while level:
            depth += 1
            level = [child for node in level for child in node.children]
        return depth
