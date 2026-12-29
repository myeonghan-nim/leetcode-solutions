class Solution:
    def lastVisitedIntegers(self, nums: List[int]) -> List[int]:
        # 앞에 끼워 넣는 대신 뒤에 붙여 두면, 앞에서 k번째 수는 뒤에서 k번째 수가 된다. 연속한 -1의 개수 k는 양수를 만날 때 0으로 되돌린다
        # 시간 복잡도: O(n)
        seen = []
        result = []
        streak = 0
        for num in nums:
            if num == -1:
                streak += 1
                result.append(seen[-streak] if streak <= len(seen) else -1)
            else:
                seen.append(num)
                streak = 0
        return result
