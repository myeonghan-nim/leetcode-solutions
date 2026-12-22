class Solution:
    def getTargetCopy(self, original: TreeNode, cloned: TreeNode, target: TreeNode) -> TreeNode:
        # 두 트리를 같은 순서로 함께 내려가다가 원본 쪽에서 target 노드를 만나면 그때의 복제본 노드가 답이다
        # 시간 복잡도: O(n)
        stack = [(original, cloned)]
        while stack:
            node, copy = stack.pop()
            if node is target:
                return copy
            if node.left:
                stack.append((node.left, copy.left))
            if node.right:
                stack.append((node.right, copy.right))
