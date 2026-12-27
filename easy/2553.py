class Solution:
    def separateDigits(self, nums: List[int]) -> List[int]:
        # 수를 차례로 문자열로 바꿔 한 글자씩 숫자로 꺼낸다. d는 수의 최대 자릿수다
        # 시간 복잡도: O(n * d)
        return [int(digit) for num in nums for digit in str(num)]
