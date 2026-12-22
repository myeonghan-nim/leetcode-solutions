class Solution:
    def findLucky(self, arr: list[int]) -> int:
        # 수마다 개수를 세어 값과 개수가 같은 수 중 가장 큰 것을 고르고, 없으면 -1을 돌려준다
        # 시간 복잡도: O(n)
        return max((num for num, count in Counter(arr).items() if num == count), default=-1)
