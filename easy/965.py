class Solution:
    def isUnivalTree(self, root: Optional[TreeNode]) -> bool:
        # 모든 노드를 돌며 루트와 다른 값이 하나라도 있는지 확인한다
        # 시간 복잡도: O(n)
        stack = [root]
        while stack:
            node = stack.pop()
            if node:
                if node.val != root.val:
                    return False
                stack.extend((node.left, node.right))
        return True
