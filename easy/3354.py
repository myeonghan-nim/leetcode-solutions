class Solution:
    def countValidSelections(self, nums: List[int]) -> int:
        # 공이 벽돌을 깨듯 좌우를 번갈아 1씩 줄이므로 왼쪽 합과 오른쪽 합이 같으면 두 방향 모두 되고, 차이가 1이면 합이 큰 쪽으로 출발할 때만 된다
        # 시간 복잡도: O(n)
        total = sum(nums)
        left_sum = selections = 0
        for num in nums:
            if num == 0:
                difference = abs(total - 2 * left_sum)
                selections += max(0, 2 - difference)
            left_sum += num
        return selections
