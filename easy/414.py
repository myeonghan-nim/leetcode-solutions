class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        # 중복을 없앤 뒤 큰 값 3개만 뽑는다. 3개가 모두 있으면 세 번째를, 아니면 가장 큰 값을 돌려준다
        # 시간 복잡도: O(n)
        top = nlargest(3, set(nums))
        return top[2] if len(top) == 3 else top[0]
