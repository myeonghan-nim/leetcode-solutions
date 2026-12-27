class Solution:
    def maximumValue(self, strs: List[str]) -> int:
        # 숫자로만 된 문자열은 수로 바꾼 값을, 아니면 길이를 값으로 삼아 가장 큰 값을 구한다. S는 모든 문자열 길이의 합이다
        # 시간 복잡도: O(S)
        return max(int(s) if s.isdigit() else len(s) for s in strs)
