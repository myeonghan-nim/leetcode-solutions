class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        # 범위 안의 값만 더하고, 이진 탐색 트리이므로 범위를 벗어난 쪽의 서브트리는 내려가지 않는다
        # 시간 복잡도: O(n)
        total = 0
        stack = [root]
        while stack:
            node = stack.pop()
            if not node:
                continue
            if low <= node.val <= high:
                total += node.val
            if node.val > low:
                stack.append(node.left)
            if node.val < high:
                stack.append(node.right)
        return total
