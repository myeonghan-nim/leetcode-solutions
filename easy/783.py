class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        # 이진 탐색 트리를 중위 순회하면 값이 오름차순으로 나오므로, 이웃한 두 값의 차이 중 최솟값이 답이다
        # 시간 복잡도: O(n)
        answer = inf
        previous = None
        stack = []
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            if previous is not None:
                answer = min(answer, node.val - previous)
            previous = node.val
            node = node.right
        return answer
