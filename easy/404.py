class Solution:
    def sumOfLeftLeaves(self, root: Optional[TreeNode]) -> int:
        # 스택으로 DFS를 돌며 왼쪽 자식이 리프면 그 값을 더하고, 그 밖의 자식은 스택에 넣어 계속 내려간다. 노드가 최대 1000개라 재귀 한도를 피해 스택을 쓴다
        # 시간 복잡도: O(n)
        total = 0
        stack = [root]
        while stack:
            node = stack.pop()
            left, right = node.left, node.right
            if left and not (left.left or left.right):
                total += left.val
            elif left:
                stack.append(left)
            if right:
                stack.append(right)
        return total
