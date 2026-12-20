class Solution:
    def preorder(self, root: 'Node') -> List[int]:
        # 스택에서 꺼낸 노드를 기록하고, 자식을 역순으로 넣어 맨 왼쪽 자식이 먼저 꺼내지게 한다
        # 시간 복잡도: O(n)
        order = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            order.append(node.val)
            stack.extend(reversed(node.children))
        return order
