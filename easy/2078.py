class Solution:
    def maxDistance(self, colors: List[int]) -> int:
        # 가장 먼 쌍에는 첫 집이나 마지막 집이 반드시 들어간다. 첫 집과 색이 다른 가장 오른쪽 집, 마지막 집과 색이 다른 가장 왼쪽 집을 찾아 더 먼 쪽을 고른다
        # 시간 복잡도: O(n)
        n = len(colors)
        right = n - 1
        while colors[right] == colors[0]:
            right -= 1
        left = 0
        while colors[left] == colors[-1]:
            left += 1
        return max(right, n - 1 - left)
