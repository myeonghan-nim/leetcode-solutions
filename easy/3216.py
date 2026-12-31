class Solution:
    def getSmallestString(self, s: str) -> str:
        # 앞자리가 작아질수록 문자열이 작아지므로, 홀짝이 같으면서 앞이 더 큰 이웃 쌍 중 가장 왼쪽의 것을 바꾼다
        # 시간 복잡도: O(n)
        for i in range(len(s) - 1):
            left, right = s[i], s[i + 1]
            if left > right and int(left) % 2 == int(right) % 2:
                return s[:i] + right + left + s[i + 2 :]
        return s
