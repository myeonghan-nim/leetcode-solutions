class Solution:
    def diStringMatch(self, s: str) -> List[int]:
        # 'I'에는 남은 수 중 가장 작은 수를, 'D'에는 가장 큰 수를 놓으면 다음 수가 반드시 더 크거나 작아진다
        # 시간 복잡도: O(n)
        low, high = 0, len(s)
        permutation = []
        for char in s:
            if char == 'I':
                permutation.append(low)
                low += 1
            else:
                permutation.append(high)
                high -= 1
        return permutation + [low]
