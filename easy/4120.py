class Solution:
    def countDominantElements(self, nums: List[int]) -> int:
        # 원소마다 실제로 있는 이웃만 모아 평균과 비교한다. 나눗셈 대신 양변에 이웃 수를 곱해 정수끼리 비교하고, 이웃이 없으면 0 >= 0이 되어 저절로 지배 원소로 센다
        # 시간 복잡도: O(n)
        count = 0
        for i, num in enumerate(nums):
            neighbors = nums[max(i - 1, 0) : i] + nums[i + 1 : i + 2]  # i - 1이 -1이 되면 슬라이스가 배열 끝에서부터 잡히므로 0으로 막는다
            if num * len(neighbors) >= sum(neighbors):
                count += 1
        return count
