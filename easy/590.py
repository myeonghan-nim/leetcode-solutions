class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        # 노드, 오른쪽 자식부터 왼쪽 자식 순으로 기록한 뒤 뒤집으면 후위 순회 순서가 된다
        # 시간 복잡도: O(n)
        order = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            order.append(node.val)
            stack.extend(node.children)
        return order[::-1]
