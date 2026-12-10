class Solution:
    def reverseBits(self, n: int) -> int:
        # 32자리 이진 문자열로 만들어 앞뒤를 뒤집은 뒤 다시 정수로 읽는다
        # 시간 복잡도: O(1)
        return int(f"{n:032b}"[::-1], 2)
