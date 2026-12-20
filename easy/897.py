class Solution:
    def increasingBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # 중위 순회로 작은 값부터 노드를 꺼내, 꺼낸 노드를 앞 노드의 오른쪽 자식으로 이어 붙인다
        # 시간 복잡도: O(n)
        dummy = tail = TreeNode()
        stack = []
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            node.left = None  # 왼쪽 서브트리는 이미 앞에 이어 붙였으므로 끊는다
            tail.right = node
            tail = node
            node = node.right
        return dummy.right
