class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        # 수를 문자열로 바꿔 가장 큰 숫자를 자릿수만큼 되풀이한 것이 암호화한 값이다. d는 수의 자릿수다
        # 시간 복잡도: O(n·d)
        return sum(int(max(digits) * len(digits)) for digits in map(str, nums))
