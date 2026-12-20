class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        # 트리를 돌며 지금까지 본 값을 집합에 넣고, k에서 현재 값을 뺀 짝이 이미 있는지 확인한다
        # 시간 복잡도: O(n)
        seen = set()
        stack = [root]
        while stack:
            node = stack.pop()
            if not node:
                continue
            if k - node.val in seen:
                return True
            seen.add(node.val)
            stack.extend((node.left, node.right))
        return False
