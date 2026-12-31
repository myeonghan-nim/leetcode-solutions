class Solution:
    def countKeyChanges(self, s: str) -> int:
        # 대소문자는 같은 키이므로 모두 소문자로 바꾼 뒤, 바로 앞 글자와 다른 자리를 센다
        # 시간 복잡도: O(n)
        lowered = s.lower()
        return sum(lowered[i] != lowered[i - 1] for i in range(1, len(lowered)))
