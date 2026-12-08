class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # 두 노드가 모두 비었으면 같고, 한쪽만 비었거나 값이 다르면 다르며, 그 밖에는 왼쪽과 오른쪽 서브트리를 각각 재귀로 비교한다
        # 시간 복잡도: O(n)
        if p is None or q is None:
            return p is q
        return p.val == q.val and self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
