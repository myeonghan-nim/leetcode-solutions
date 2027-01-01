class Solution:
    def uniformArray(self, nums1: List[int]) -> bool:
        # 홀수가 하나라도 있으면 홀수는 그대로 두고 짝수에서는 그 홀수를 빼서 모두 홀수로 만든다. 홀수가 없으면 이미 모두 짝수이므로 언제나 가능하다
        # 시간 복잡도: O(1)
        return True
