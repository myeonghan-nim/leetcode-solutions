class Solution:
    def prefixesDivBy5(self, nums: List[int]) -> List[bool]:
        # 앞자리 수를 두 배 하고 새 비트를 더하면 다음 수가 되므로, 수 자체 대신 5로 나눈 나머지만 이어 간다
        # 시간 복잡도: O(n)
        answer = []
        remainder = 0
        for bit in nums:
            remainder = (remainder * 2 + bit) % 5
            answer.append(remainder == 0)
        return answer
