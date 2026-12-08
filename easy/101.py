class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        # 왼쪽 서브트리와 오른쪽 서브트리를 거울처럼 짝지어, 바깥쪽끼리(left.left, right.right)와 안쪽끼리(left.right, right.left) 재귀로 비교한다
        # 시간 복잡도: O(n)
        def is_mirror(left: Optional[TreeNode], right: Optional[TreeNode]) -> bool:
            if left is None or right is None:
                return left is right
            return left.val == right.val and is_mirror(left.left, right.right) and is_mirror(left.right, right.left)

        return is_mirror(root.left, root.right)
