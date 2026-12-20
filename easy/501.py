class Solution:
    def findMode(self, root: Optional[TreeNode]) -> List[int]:
        # BST를 중위 순회하면 같은 값이 연속해서 나오므로, 값이 이어지는 길이를 세며 가장 긴 값들을 모은다
        # 시간 복잡도: O(n)
        modes = []
        max_count = count = 0
        prev = None
        stack = []
        node = root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()

            count = count + 1 if node.val == prev else 1
            prev = node.val
            if count > max_count:
                max_count = count
                modes = [node.val]
            elif count == max_count:
                modes.append(node.val)

            node = node.right
        return modes
