class Solution:
    def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:
        # 너비 우선 탐색으로 한 층씩 꺼내면서 그 층의 노드 값 평균을 구한다
        # 시간 복잡도: O(n)
        averages = []
        level = [root]
        while level:
            averages.append(sum(node.val for node in level) / len(level))
            level = [child for node in level for child in (node.left, node.right) if child]
        return averages
