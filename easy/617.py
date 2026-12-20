class Solution:
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:
        # root1에 합쳐 나가며, 두 트리에 모두 있는 노드는 값을 더하고 root1에만 빈 자리는 root2의 서브트리를 그대로 붙인다
        # 시간 복잡도: O(min(m, n))
        if not root1:
            return root2
        stack = [(root1, root2)]
        while stack:
            node1, node2 = stack.pop()
            if not node2:
                continue
            node1.val += node2.val
            if node1.left:
                stack.append((node1.left, node2.left))
            else:
                node1.left = node2.left
            if node1.right:
                stack.append((node1.right, node2.right))
            else:
                node1.right = node2.right
        return root1
