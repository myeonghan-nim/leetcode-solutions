class Solution:
    def repeatedStringMatch(self, a: str, b: str, x: int, y: int) -> bool:
        # 긴 문자열을 만들지 않고 b * y의 앞 len(a) + len(b)글자만 a의 반복 안에서 찾는다. 이만큼이 맞으면 두 주기를 함께 갖는 문자열은 더 짧은 공통 주기를 갖는다는 성질(Fine-Wilf 정리)로 나머지도 전부 맞는다
        # 시간 복잡도: O(len(a) + len(b))
        total_a, total_b = len(a) * x, len(b) * y
        if total_b > total_a:
            return False

        probe_length = min(total_b, len(a) + len(b))
        probe = (b * (probe_length // len(b) + 1))[:probe_length]
        window_length = len(a) - 1 + probe_length  # a의 반복은 len(a)칸마다 같으므로 시작 위치는 0부터 len(a) - 1까지만 보면 된다
        window = (a * (window_length // len(a) + 1))[:window_length]

        start = window.find(probe)  # 가장 앞선 위치가 뒤쪽에 글자를 가장 많이 남기므로, 그 위치에서 길이가 모자라면 다른 위치도 모자란다
        return start != -1 and start + total_b <= total_a
