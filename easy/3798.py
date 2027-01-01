class Solution:
    def largestEven(self, s: str) -> str:
        # 짝수가 되려면 마지막 글자가 2여야 하고, 글자를 적게 지울수록 큰 수가 된다. 그래서 끝에 붙은 1만 지운다
        # 시간 복잡도: O(n)
        return s.rstrip("1")
