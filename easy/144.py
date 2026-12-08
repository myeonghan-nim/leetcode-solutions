class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # 스택에서 꺼낸 노드를 바로 기록하고, 왼쪽 자식이 먼저 나오도록 오른쪽 자식부터 스택에 넣는다
        # 시간 복잡도: O(n)
        values = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            values.append(node.val)
            stack.extend(child for child in (node.right, node.left) if child)
        return values
