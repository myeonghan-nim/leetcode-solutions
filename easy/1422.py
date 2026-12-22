class Solution:
    def maxScore(self, s: str) -> int:
        # 자르는 위치를 왼쪽에서 오른쪽으로 옮기며 왼쪽의 0 개수와 오른쪽의 1 개수를 하나씩 고쳐 가고, 그 합의 최댓값을 남긴다
        # 시간 복잡도: O(n)
        zeros_left = 0
        ones_right = s.count("1")
        best = 0
        for char in s[:-1]:
            if char == "0":
                zeros_left += 1
            else:
                ones_right -= 1
            best = max(best, zeros_left + ones_right)
        return best
