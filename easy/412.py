class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        # 3의 배수면 Fizz, 5의 배수면 Buzz를 이어 붙인다. 둘 다 아니면 빈 문자열이 되므로 or로 숫자 문자열을 대신 쓴다
        # 시간 복잡도: O(n)
        return ['Fizz' * (i % 3 == 0) + 'Buzz' * (i % 5 == 0) or str(i) for i in range(1, n + 1)]
