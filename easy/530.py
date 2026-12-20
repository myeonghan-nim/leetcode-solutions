class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        # BST를 중위 순회하면 값이 정렬된 순서로 나오므로, 최소 차이는 이웃한 두 값의 차이 중 하나다
        # 시간 복잡도: O(n)
        min_diff = inf
        prev = -inf
        stack = []
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()

            min_diff = min(min_diff, node.val - prev)
            prev = node.val

            node = node.right
        return min_diff
