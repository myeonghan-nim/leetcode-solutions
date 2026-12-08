class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        # 스택으로 DFS를 돌며 각 노드까지 남은 합을 함께 들고 내려가, 리프에서 남은 합이 0이 되면 참이다. 노드가 최대 5000개라 재귀 한도를 피해 스택을 쓴다
        # 시간 복잡도: O(n)
        stack = [(root, targetSum)] if root else []
        while stack:
            node, remaining = stack.pop()
            remaining -= node.val
            if not (node.left or node.right) and remaining == 0:
                return True
            stack.extend((child, remaining) for child in (node.left, node.right) if child)
        return False
