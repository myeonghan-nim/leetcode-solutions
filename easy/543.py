class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # 후위 순회로 각 노드의 높이를 구하고, 노드를 지나는 가장 긴 경로(왼쪽 높이 + 오른쪽 높이)의 최댓값을 지름으로 삼는다
        # 시간 복잡도: O(n)
        height = {None: 0}
        diameter = 0
        stack = [(root, False)]
        while stack:
            node, children_done = stack.pop()
            if not node:
                continue
            if children_done:
                left, right = height[node.left], height[node.right]
                diameter = max(diameter, left + right)
                height[node] = max(left, right) + 1
            else:
                stack.extend([(node, True), (node.left, False), (node.right, False)])
        return diameter
