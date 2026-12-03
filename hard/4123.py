class Solution:
    def minCost(self, nums: List[int]) -> int:
        # 맨 앞과 맨 끝 원소는 어떻게 지워도 비용에 들어간다. 그 사이 원소는 짝수 개이기만 하면 아무 조합이나 비용에 넣을 수 있으므로, 음수를 모두 고르고 개수가 홀수이면 절댓값이 가장 작은 원소 하나로 짝을 맞춘다
        # 시간 복잡도: O(n)
        inner = nums[1:-1]
        negatives = [num for num in inner if num < 0]
        cost = nums[0] + nums[-1] + sum(negatives)
        if len(negatives) % 2:
            cost += min(abs(num) for num in inner)  # 음수 하나를 빼든 0 이상인 수 하나를 더 넣든, 늘어나는 비용은 그 수의 절댓값이다
        return cost
