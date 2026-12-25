class Solution:
    def secondHighest(self, s: str) -> int:
        # 문자열에 나온 숫자를 집합으로 모아 중복을 없애고 정렬한 뒤 뒤에서 둘째 값을 고른다. 숫자는 많아야 10종류라 정렬 비용은 상수다
        # 시간 복잡도: O(n)
        digits = sorted({int(ch) for ch in s if ch.isdigit()})
        return digits[-2] if len(digits) >= 2 else -1
