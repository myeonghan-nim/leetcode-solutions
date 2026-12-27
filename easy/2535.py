class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        # 원소의 합에서 모든 자릿수의 합을 뺀다. 양수는 자기 자릿수의 합보다 작을 수 없어 절댓값을 따로 구할 필요가 없다. d는 수의 최대 자릿수다
        # 시간 복잡도: O(n * d)
        return sum(nums) - sum(int(digit) for num in nums for digit in str(num))
