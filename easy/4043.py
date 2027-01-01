class Solution:
    def countRotations(self, s: str, k: int) -> int:
        # 문자열을 원으로 이으면 회전은 이웃한 쌍 하나를 끊는 것과 같다. 같은 글자 쌍이 p개일 때 그중 하나를 끊는 p가지는 점수가 p - 1, 나머지 n - p가지는 p다
        # 시간 복잡도: O(n)
        n = len(s)
        equal_pairs = sum(s[i] == s[i - 1] for i in range(n))  # i가 0이면 s[-1]과 비교해 끝과 처음을 잇는 쌍도 센다
        if k == equal_pairs:
            return n - equal_pairs
        if k == equal_pairs - 1:
            return equal_pairs
        return 0
