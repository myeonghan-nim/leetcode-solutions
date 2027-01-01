class Solution:
    def sortByReflection(self, nums: List[int]) -> List[int]:
        # (이진수를 뒤집은 값, 원래 값)을 기준으로 정렬한다. int()가 뒤집힌 문자열의 앞쪽 0을 알아서 떼어 준다. M은 배열의 최댓값이다
        # 시간 복잡도: O(n log n + n log M)
        return sorted(nums, key=lambda num: (int(f"{num:b}"[::-1], 2), num))
