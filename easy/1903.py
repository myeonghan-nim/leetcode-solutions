class Solution:
    def largestOddNumber(self, num: str) -> str:
        # 홀수는 마지막 자리가 홀수이고, 앞에서 시작해 길수록 값이 크다. 그래서 끝에 붙은 짝수 숫자만 떼어 내면 가장 큰 홀수가 남는다
        # 시간 복잡도: O(n)
        return num.rstrip("02468")
