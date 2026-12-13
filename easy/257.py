class Solution:
    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        # DFS로 내려가며 지나온 값을 이어 붙이고, 리프에 닿으면 그 경로 문자열을 결과에 넣는다
        # 시간 복잡도: O(n·h), h = 트리 높이 (경로 문자열을 만드는 비용)
        paths = []

        def dfs(node, path):
            if not node:
                return
            path += str(node.val)
            if not node.left and not node.right:
                paths.append(path)
                return
            dfs(node.left, path + '->')
            dfs(node.right, path + '->')

        dfs(root, '')
        return paths
