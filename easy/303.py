class NumArray:
    # prefix[i]에 앞 i개 원소의 합을 미리 쌓아 두면, 구간 합은 두 누적 합의 차 하나로 구할 수 있다
    # 시간 복잡도: 초기화 O(n), sumRange O(1)

    def __init__(self, nums: List[int]):
        self.prefix = [0]
        for num in nums:
            self.prefix.append(self.prefix[-1] + num)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]
