class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        # 한 번의 연산으로 가장 작은 양수를 빼면 그 값과 같은 원소가 모두 0이 되므로, 0이 아닌 서로 다른 값의 수만큼 연산이 필요하다
        # 시간 복잡도: O(n)
        return len(set(nums) - {0})
