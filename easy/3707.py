class Solution:
    def scoreBalance(self, s: str) -> bool:
        # 왼쪽 점수를 쌓아 가며 그 두 배가 전체 점수와 같아지는 곳을 찾는다. 점수는 모두 양수라, 같아지는 곳에서는 오른쪽이 비어 있을 수 없다
        # 시간 복잡도: O(n)
        scores = [ord(char) - ord("a") + 1 for char in s]
        total = sum(scores)
        left = 0
        for score in scores:
            left += score
            if left * 2 == total:
                return True
        return False
