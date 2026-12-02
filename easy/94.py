class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # 중위 순회 = 왼쪽 서브트리 → 자기 자신 → 오른쪽 서브트리. 왼쪽으로 내려가는 길을 스택에 쌓아 두고, 꺼낸 노드를 기록한 뒤 그 오른쪽 서브트리로 넘어간다
        # 시간 복잡도: O(n)
        result = []
        stack = []
        node = root
        while node or stack:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            result.append(node.val)
            node = node.right
        return result
