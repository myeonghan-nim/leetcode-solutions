class Solution:
    def checkTree(self, root: Optional[TreeNode]) -> bool:
        # 루트의 값이 두 자식의 값을 더한 것과 같은지 확인한다
        # 시간 복잡도: O(1)
        return root.val == root.left.val + root.right.val
