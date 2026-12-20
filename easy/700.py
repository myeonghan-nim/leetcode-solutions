class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # 이진 탐색 트리이므로 찾는 값이 작으면 왼쪽, 크면 오른쪽으로만 내려간다
        # 시간 복잡도: O(h)
        while root and root.val != val:
            root = root.left if val < root.val else root.right
        return root
