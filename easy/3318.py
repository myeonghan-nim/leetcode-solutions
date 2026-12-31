class Solution:
    def findXSum(self, nums: List[int], k: int, x: int) -> List[int]:
        # 구간을 한 칸씩 밀며 값의 개수를 고쳐 나가고, 구간마다 (개수, 값)이 큰 순서로 x개를 골라 개수와 값을 곱해 더한다
        # 시간 복잡도: O(n·k log x)
        counts = Counter(nums[: k - 1])
        x_sums = []
        for right in range(k - 1, len(nums)):
            counts[nums[right]] += 1
            top = nlargest(x, ((count, num) for num, count in counts.items()))
            x_sums.append(sum(count * num for count, num in top))

            oldest = nums[right - k + 1]
            counts[oldest] -= 1
            # 개수가 0인 값을 지워야 counts의 크기가 k를 넘지 않는다
            if counts[oldest] == 0:
                del counts[oldest]
        return x_sums
