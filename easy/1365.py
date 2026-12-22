class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        # 값이 0에서 100까지뿐이라 값별 개수를 한 칸 뒤에 세어 누적하면, counts[v]가 v보다 작은 수의 개수가 된다
        # 시간 복잡도: O(n)
        counts = [0] * 102
        for num in nums:
            counts[num + 1] += 1
        for value in range(1, 101):
            counts[value] += counts[value - 1]
        return [counts[num] for num in nums]
