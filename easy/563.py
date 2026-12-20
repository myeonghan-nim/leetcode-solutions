class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        # 후위 순회로 각 서브트리의 합을 구하고, 노드마다 왼쪽 합과 오른쪽 합의 차이 절댓값을 기울기로 더한다
        # 시간 복잡도: O(n)
        subtree_sum = {None: 0}
        tilt = 0
        stack = [(root, False)]
        while stack:
            node, children_done = stack.pop()
            if not node:
                continue
            if children_done:
                left, right = subtree_sum[node.left], subtree_sum[node.right]
                tilt += abs(left - right)
                subtree_sum[node] = left + right + node.val
            else:
                stack.extend([(node, True), (node.left, False), (node.right, False)])
        return tilt
