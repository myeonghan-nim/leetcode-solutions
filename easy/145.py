class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # 루트, 오른쪽, 왼쪽 순서로 방문한 결과를 뒤집으면 왼쪽, 오른쪽, 루트 순서인 후위 순회가 된다
        # 시간 복잡도: O(n)
        values = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            values.append(node.val)
            stack.extend(child for child in (node.left, node.right) if child)
        return values[::-1]
