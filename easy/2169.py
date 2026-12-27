class Solution:
    def countOperations(self, num1: int, num2: int) -> int:
        # 큰 수에서 작은 수를 빼는 일은 큰 수가 작은 수보다 작아질 때까지 이어지므로, 그 횟수인 몫을 한 번에 더하고 나머지로 바꾼다 (유클리드 호제법)
        # 시간 복잡도: O(log max(num1, num2))
        operations = 0
        while num1 and num2:
            operations += num1 // num2
            num1, num2 = num2, num1 % num2
        return operations
