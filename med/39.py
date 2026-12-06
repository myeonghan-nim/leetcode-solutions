class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        # 후보를 정렬하고, 다음 수는 직전에 고른 후보의 위치부터만 고르게 하는 백트래킹이다. 조합이 항상 오름차순으로만 만들어지므로 순서만 다른 같은 조합이 두 번 나오지 않는다
        # 시간 복잡도: 최악 O(n^(t/m)), n = len(candidates), t = target, m = 가장 작은 후보. 조합 길이가 t/m 이하이고 자리마다 후보를 최대 n개 본다
        candidates.sort()
        result = []
        chosen = []

        def choose(start: int, remaining: int) -> None:
            if remaining == 0:
                result.append(chosen[:])
                return
            for index in range(start, len(candidates)):
                candidate = candidates[index]
                if candidate > remaining:
                    break  # 정렬되어 있으므로 뒤의 후보도 모두 넘친다
                chosen.append(candidate)
                choose(index, remaining - candidate)  # index + 1이 아니라 index를 넘겨야 같은 후보를 다시 고를 수 있다
                chosen.pop()

        choose(0, target)
        return result
