class Solution:
    def countAndSay(self, n: int) -> str:
        # '1'에서 출발해 직전 문자열을 n - 1번 압축한다. 압축은 같은 글자가 이어지는 구간마다 구간 길이와 그 글자를 차례로 적는 것이다
        # 시간 복잡도: O(L), L = 답의 길이. 문자열이 단계마다 약 1.3배씩 길어지므로 앞 단계 길이를 모두 더해도 마지막 길이에 비례한다
        term = '1'
        for _ in range(n - 1):
            pieces = []
            start = 0
            for end in range(1, len(term) + 1):
                if end == len(term) or term[end] != term[start]:
                    pieces.append(f'{end - start}{term[start]}')
                    start = end
            term = ''.join(pieces)
        return term
