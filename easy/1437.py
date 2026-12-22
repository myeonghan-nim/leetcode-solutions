class Solution:
    def kLengthApart(self, nums: list[int], k: int) -> bool:
        # 직전 1의 위치를 기억해 두고, 새 1을 만날 때마다 그 사이 칸 수가 k 이상인지 확인한다
        # 시간 복잡도: O(n)
        last_one = -k - 1
        for i, num in enumerate(nums):
            if num == 1:
                if i - last_one - 1 < k:
                    return False
                last_one = i
        return True
