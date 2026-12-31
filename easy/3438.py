class Solution:
    def findValidPair(self, s: str) -> str:
        # 숫자마다 나온 횟수를 세어 두고, 이웃한 두 숫자가 서로 다르면서 각각 자기 값만큼 나왔는지 앞에서부터 확인한다
        # 시간 복잡도: O(n)
        counts = Counter(s)
        for left, right in zip(s, s[1:]):
            if left != right and counts[left] == int(left) and counts[right] == int(right):
                return left + right
        return ""
