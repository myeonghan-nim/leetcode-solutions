class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # 빈 자식까지 표시해 전위 순회로 직렬화하면 트리가 하나로 정해지므로, subRoot의 문자열이 root의 문자열 안에 있는지 확인한다
        # 시간 복잡도: O(m + n)
        def serialize(node):
            parts = []
            stack = [node]
            while stack:
                node = stack.pop()
                if not node:
                    parts.append('#')
                    continue
                parts.append(str(node.val))
                stack.extend([node.right, node.left])
            # 양 끝에도 구분자를 붙여야 값 2가 12나 23의 일부와 맞춰지지 않는다
            return ',' + ','.join(parts) + ','

        return serialize(subRoot) in serialize(root)
