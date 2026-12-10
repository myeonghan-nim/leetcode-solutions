class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # 각 노드에서 왼쪽과 오른쪽 자식을 맞바꾸고, 두 서브트리도 재귀로 똑같이 뒤집는다
        # 시간 복잡도: O(n)
        if root:
            root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
