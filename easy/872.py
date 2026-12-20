class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        # 두 트리의 잎을 왼쪽부터 같은 순서로 모아 두 목록이 같은지 비교한다
        # 시간 복잡도: O(n + m)
        def leaves(root: Optional[TreeNode]) -> List[int]:
            values = []
            stack = [root]
            while stack:
                node = stack.pop()
                if not node:
                    continue
                if not node.left and not node.right:
                    values.append(node.val)
                stack.extend((node.right, node.left))  # 왼쪽 자식이 먼저 꺼내지도록 오른쪽부터 넣는다
            return values

        return leaves(root1) == leaves(root2)
