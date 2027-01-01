class Solution:
    def minimumFlips(self, n: int) -> int:
        # 뒤집는 대상은 s뿐이고 비교할 문자열은 원래 s를 거꾸로 쓴 것으로 정해져 있다. 그래서 둘이 서로 다른 자리의 수가 답이다
        # 시간 복잡도: O(log n)
        bits = f"{n:b}"
        return sum(bit != mirrored for bit, mirrored in zip(bits, reversed(bits)))
