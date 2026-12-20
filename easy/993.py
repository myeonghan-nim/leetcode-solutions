class Solution:
    def isCousins(self, root: Optional[TreeNode], x: int, y: int) -> bool:
        # 한 층씩 내려가며 x와 y의 부모를 기록하고, 같은 층에서 둘 다 나왔을 때 부모가 다른지 확인한다
        # 시간 복잡도: O(n)
        level = [(root, None)]
        while level:
            parents = {node.val: parent for node, parent in level}
            if x in parents or y in parents:
                return x in parents and y in parents and parents[x] is not parents[y]
            level = [(child, node) for node, _ in level for child in (node.left, node.right) if child]
        return False
