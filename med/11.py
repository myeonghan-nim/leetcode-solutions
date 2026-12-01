class Solution:
    def maxArea(self, height: list[int]) -> int:
        # 양 끝에서 시작해 더 낮은 쪽 선을 안으로 옮긴다. 낮은 선을 그대로 두면 폭만 줄고 높이는 그 선을 넘지 못하므로, 그 선을 쓰는 나머지 쌍은 볼 필요가 없다
        # 시간 복잡도: O(n)
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            best = max(best, (right - left) * min(height[left], height[right]))
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best
