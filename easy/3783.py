class Solution:
    def mirrorDistance(self, n: int) -> int:
        # 문자열로 뒤집은 뒤 정수로 바꿔 차이를 구한다. int()가 뒤집힌 문자열의 앞쪽 0을 알아서 떼어 준다
        # 시간 복잡도: O(log n)
        return abs(n - int(str(n)[::-1]))
