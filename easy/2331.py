class Solution:
    def evaluateTree(self, root: Optional[TreeNode]) -> bool:
        # 잎이면 값을 그대로 돌려주고, 아니면 두 자식을 먼저 계산해 값이 2면 OR로, 3이면 AND로 합친다
        # 시간 복잡도: O(n)
        if not root.left:
            return root.val == 1
        left, right = self.evaluateTree(root.left), self.evaluateTree(root.right)
        return (left or right) if root.val == 2 else (left and right)
