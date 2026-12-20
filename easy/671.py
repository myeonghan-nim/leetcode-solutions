class Solution:
    def findSecondMinimumValue(self, root: Optional[TreeNode]) -> int:
        # 부모 값이 두 자식 중 작은 값이므로 루트가 최솟값이고, 루트보다 큰 값을 처음 만나는 노드에서 더 내려가지 않고 그중 최솟값을 고른다
        # 시간 복잡도: O(n)
        smallest = root.val
        answer = inf
        stack = [root]
        while stack:
            node = stack.pop()
            if not node:
                continue
            if node.val > smallest:
                answer = min(answer, node.val)  # 아래 노드는 모두 이 값 이상이라 더 볼 필요가 없다
            else:
                stack.extend((node.left, node.right))
        return answer if answer != inf else -1
