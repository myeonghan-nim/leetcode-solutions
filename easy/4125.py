class Solution:
    def findMirrorException(self, nums: List[int]) -> int:
        # nums를 집합에 담아 두고, 각 수의 자릿수를 뒤집은 값이 집합에 없는 수를 찾는다. int()가 뒤집힌 문자열의 앞쪽 0을 알아서 떼어 준다
        # 시간 복잡도: O(n·d), d = 수의 자릿수
        seen = set(nums)
        for num in nums:
            if int(str(num)[::-1]) not in seen:
                return num
        return -1
