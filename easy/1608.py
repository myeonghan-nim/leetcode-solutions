class Solution:
    def specialArray(self, nums: list[int]) -> int:
        # x는 n을 넘을 수 없으므로 n 이상인 수는 n으로 몰아 개수를 세고, x를 n부터 내리며 x 이상인 수의 개수가 x와 같아지는지 본다
        # 시간 복잡도: O(n)
        n = len(nums)
        counts = [0] * (n + 1)
        for num in nums:
            counts[min(num, n)] += 1
        at_least = 0
        for x in range(n, 0, -1):
            at_least += counts[x]
            if at_least == x:
                return x
        return -1
