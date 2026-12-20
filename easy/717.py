class Solution:
    def isOneBitCharacter(self, bits: List[int]) -> bool:
        # 앞에서부터 0이면 한 칸, 1이면 두 칸을 한 글자로 읽어 나가 마지막 칸에서 새 글자가 시작되는지 확인한다
        # 시간 복잡도: O(n)
        i = 0
        while i < len(bits) - 1:
            i += bits[i] + 1
        return i == len(bits) - 1
